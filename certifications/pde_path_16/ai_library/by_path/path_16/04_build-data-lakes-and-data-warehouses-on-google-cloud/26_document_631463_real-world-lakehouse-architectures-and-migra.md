# Real-world lakehouse architectures and migration strategies

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631463` (kind: `document`, order: 26)
- Chunks: 8 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631463

## [page] Advanced Lakehouse Patterns and Data Governance - Real-world lakehouse architectures and migration strategies | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `39f207fce373d1f8` | Provenance: `extracted_page`

# Advanced Lakehouse Patterns and Data Governance - Real-world lakehouse architectures and migration strategies | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631463

Download document

Previous

Next

## [recovered_document] document: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `e2c379b2bbf3dbad` | Provenance: `recovered_local_resource`

## Real-world lakehouse architectures and migration

Real-world lakehouse architectures and migration

You’ve covered the core components of a modern data lakehouse on Google Cloud, from governance and security to advanced analytics and machine learning. Now, you will bring it all together by examining recommended architectural patterns and discussing how a company like Cymbal might migrate from a traditional data architecture to a lakehouse.

While every organization’s needs are unique, there are proven patterns for building a lakehouse on Google Cloud.

The medallion architecture

This architecture organizes data into three distinct zones: Bronze, Silver, and Gold.
Select each tab to learn more.

BRONZE ZONE (RAW DATA)
SILVER ZONE (CLEANSED AND CONFORMED DATA)
GOLD ZONE (CURATED BUSINESS-LEVEL DATA)

This is the landing zone for all raw data. For Cymbal, this would include:

Clickstream data from their website, streamed in real-time through Pub/Sub and landing in a Cloud Storage bucket.

Batch exports of transactional data from their e-commerce database, saved as CSV or Avro files in Cloud Storage.

JSON data from their social media marketing campaigns.

The data in the bronze zone is normally immutable; it's a historical record of what was received.

Migration strategies

For a company like Cymbal, which might be running on a traditional on-premises data warehouse like Teradata or Hadoop, migrating to a cloud-native lakehouse is a significant project. A complete, one-time migration is often too risky and disruptive. Instead, a phased, use-case-driven approach is usually more successful.

1
2
3
4
5
1 of 6
Migration strategy

Let's review potential migration strategy for Cymbal.

START
2 of 6
Step 1
Establish the foundation

## [recovered_document] document: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `dcc92f21d1516b3c` | Provenance: `recovered_local_resource`

The first step is to set up the core infrastructure on Google Cloud.

This includes:

Setting up a Google Cloud project with the appropriate IAM permissions and networking.

Creating Cloud Storage buckets for the Bronze, Silver, and Gold zones.

Setting up Knowledge Catalog to manage metadata and governance across the new lakehouse.

3 of 6
Step 2
Start with a high-impact use case

Instead of migrating everything at once, Cymbal could pick one specific business problem to solve. A great candidate would be marketing analytics.

This is an area where having access to both structured and unstructured data can provide significant value.

4 of 6
Step 3
Migrate the data

For the marketing analytics use case, they would need to migrate relevant data.

This could involve:

Using BigQuery Data Transfer Service to set up recurring transfers of their existing sales and customer data from their on-premises warehouse to BigQuery.

Setting up a data pipeline with a tool like Dataflow to ingest new, real-time clickstream data into their Cloud Storage Bronze zone.

5 of 6
Step 4
Build the new pipelines and reports

With the data flowing into Google Cloud, they can start building the new data pipelines to populate their Silver and Gold zones.

The marketing team can then build new dashboards and reports in a tool like Looker, pointing them to the new Gold tables in BigQuery.

6 of 6
Step 5
Decommission and iterate

Once the new marketing analytics solution is running successfully and business users approve the solution, they can decommission the old on-premises marketing reports. This demonstrates value and builds momentum for the next phase of the migration.

## [recovered_document] document: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `d5e1fca4733e541a` | Provenance: `recovered_local_resource`

They can then repeat this process for other use cases, such as supply chain optimization or financial reporting, gradually migrating more workloads to the cloud.

CONTINUE

## [rise_deep_observation] Observación: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `4fcdecea19f712e6` | Provenance: `visible_rise_state_not_full_coverage`

# Real-world lakehouse architectures and migration

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631463
Identificador Rise: `4wmh_9M0FuSVgn8r-Z247XJZ6RWhmiSe`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `Jn0WdjVzn1n5KEetL3hKUrsZ5B2UC1zx`

You’ve covered the core components of a modern data lakehouse on Google Cloud, from governance and security to advanced analytics and machine learning. Now, you will bring it all together by examining recommended architectural patterns and discussing how a company like Cymbal might migrate from a traditional data architecture to a lakehouse.

## Bloque `5ou7_kScEdbjXRJeL3MFxu8WCn9SOt9m`

*(sin texto visible)*

## Bloque `FGAp9lm-RkaTHttR5hXyfJiF88mu3UAF`

While every organization’s needs are unique, there are proven patterns for building a lakehouse on Google Cloud.

## Bloque `i3tZ4EB7_E6W51QmxTXnt1IvAZGDeClZ`

*(sin texto visible)*

## Bloque `X-gwjn_6aeniRCq_m_ImUTgSWnd4HBS9`

The medallion architecture

This architecture organizes data into three distinct zones: Bronze, Silver, and Gold.
Select each tab to learn more.

## Bloque `cmfd0gnfh046l3j7e0hg4vs4r`

BRONZE ZONE (RAW DATA)
SILVER ZONE (CLEANSED AND CONFORMED DATA)
GOLD ZONE (CURATED BUSINESS-LEVEL DATA)

This is the landing zone for all raw data. For Cymbal, this would include:

Clickstream data from their website, streamed in real-time through Pub/Sub and landing in a Cloud Storage bucket.

Batch exports of transactional data from their e-commerce database, saved as CSV or Avro files in Cloud Storage.

JSON data from their social media marketing campaigns.

The data in the bronze zone is normally immutable; it's a historical record of what was received.

## [rise_deep_observation] Observación: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `0ec82a56ee3308bc` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: SILVER ZONE (CLEANSED AND CONFORMED DATA)

BRONZE ZONE (RAW DATA)
SILVER ZONE (CLEANSED AND CONFORMED DATA)
GOLD ZONE (CURATED BUSINESS-LEVEL DATA)

In this zone, the data is cleaned, validated, and enriched. This is where initial transformations happen. For Cymbal, this would involve:

Parsing the raw clickstream data to create structured sessions.

Joining the transactional data with customer dimension tables.

Standardizing date and time formats.

Data in the Silver zone is often stored in an open format like Parquet or as Lakehouse tables, making it queryable through BigQuery but still residing in Cloud Storage.

### Estado visible: GOLD ZONE (CURATED BUSINESS-LEVEL DATA)

BRONZE ZONE (RAW DATA)
SILVER ZONE (CLEANSED AND CONFORMED DATA)
GOLD ZONE (CURATED BUSINESS-LEVEL DATA)

This is the final, highly refined layer. The data here is aggregated and optimized for analytics and reporting. This data almost always resides in native BigQuery tables for maximum query performance. For Cymbal, this would be their single source of truth for key business metrics.

Examples include:

Aggregated daily sales tables.

Customer 360-degree view tables.

Inventory performance summaries.

## Bloque `oRutLeyJzIp7WURtTpZ1B_DM5f1Bvtr2`

*(sin texto visible)*

## Bloque `cmfd14yix048y3j7ep7bu8n40`

Migration strategies

For a company like Cymbal, which might be running on a traditional on-premises data warehouse like Teradata or Hadoop, migrating to a cloud-native lakehouse is a significant project. A complete, one-time migration is often too risky and disruptive. Instead, a phased, use-case-driven approach is usually more successful.

## Bloque `cmfd16frd049p3j7euvvwtylw`

1
2
3
4
5
1 of 6
Migration strategy

Let's review potential migration strategy for Cymbal.

## [rise_deep_observation] Observación: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `99a1e0d3536466dc` | Provenance: `visible_rise_state_not_full_coverage`

START
2 of 6
Step 1
Establish the foundation

The first step is to set up the core infrastructure on Google Cloud.

This includes:

Setting up a Google Cloud project with the appropriate IAM permissions and networking.

Creating Cloud Storage buckets for the Bronze, Silver, and Gold zones.

Setting up Knowledge Catalog to manage metadata and governance across the new lakehouse.

3 of 6
Step 2
Start with a high-impact use case

Instead of migrating everything at once, Cymbal could pick one specific business problem to solve. A great candidate would be marketing analytics.

This is an area where having access to both structured and unstructured data can provide significant value.

4 of 6
Step 3
Migrate the data

For the marketing analytics use case, they would need to migrate relevant data.

This could involve:

Using BigQuery Data Transfer Service to set up recurring transfers of their existing sales and customer data from their on-premises warehouse to BigQuery.

Setting up a data pipeline with a tool like Dataflow to ingest new, real-time clickstream data into their Cloud Storage Bronze zone.

5 of 6
Step 4
Build the new pipelines and reports

With the data flowing into Google Cloud, they can start building the new data pipelines to populate their Silver and Gold zones.

The marketing team can then build new dashboards and reports in a tool like Looker, pointing them to the new Gold tables in BigQuery.

6 of 6
Step 5
Decommission and iterate

Once the new marketing analytics solution is running successfully and business users approve the solution, they can decommission the old on-premises marketing reports. This demonstrates value and builds momentum for the next phase of the migration.

## [rise_deep_observation] Observación: 631463
Source: https://www.skills.google/paths/16/course_templates/54/documents/631463
ID: `be0b24a3e5148461` | Provenance: `visible_rise_state_not_full_coverage`

They can then repeat this process for other use cases, such as supply chain optimization or financial reporting, gradually migrating more workloads to the cloud.

## Bloque `cmfd1r23r04pi3j7e8bknlfnh`

CONTINUE

Imagen visible: `images/104448619d062089.png`
Descripción:

Imagen visible: `images/5f06efcacb79f264.png`
Descripción:

Imagen visible: `images/1cab136f5c35ee63.png`
Descripción:

