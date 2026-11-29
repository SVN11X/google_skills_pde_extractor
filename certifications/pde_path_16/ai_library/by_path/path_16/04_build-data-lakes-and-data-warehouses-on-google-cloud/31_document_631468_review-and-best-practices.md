# Review and best practices

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631468` (kind: `document`, order: 31)
- Chunks: 7 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631468

## [page] Labs and Best Practices - Review and best practices | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `2021e1bf862cd5af` | Provenance: `extracted_page`

# Labs and Best Practices - Review and best practices | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631468

Download document

Previous

Next

## [recovered_document] document: 631468
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `e346c729e1d4ee7d` | Provenance: `recovered_local_resource`

## Review and best practices

Review and best practices

Building a modern lakehouse on Google Cloud

For a long time, companies relied on two separate systems: data warehouses for structured data analysis and data lakes for storing vast amounts of raw, unstructured data. This created silos, making it difficult to get a complete picture and often leading to data duplication.

The lakehouse architecture emerged as a solution, combining the best of both worlds into a single, unified platform.

This lesson will review building a modern lakehouse on Google Cloud by leveraging its powerful, open-source-based services.

Cymbal deals with a massive amount of data every day. From customer clicks on their website and mobile app to supplier inventory feeds and sales transactions, the data comes in various formats. A lakehouse architecture allows Cymbal to bring all this data together for powerful analytics and, increasingly, for building innovative AI-powered customer experiences.

1
2
3
4
5
1 of 6
Core components of a Google Cloud lakehouse

A robust and scalable lakehouse on Google Cloud is built on a foundation of several key services that work together seamlessly. Let's review what these are.

START
2 of 6
Cloud Storage

This is the heart of your lakehouse, providing a highly scalable and cost-effective object storage service. Think of it as the foundational layer where all your data, in its raw and processed forms, resides.

For Cymbal, this means storing everything from website clickstream data in JSON format to product images, supplier inventory files in CSV or Parquet, and historical data in Iceberg format.

3 of 6
BigQuery

## [recovered_document] document: 631468
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `b69568db64223db5` | Provenance: `recovered_local_resource`

This powerful, serverless data warehouse acts as the analytics engine for your lakehouse. What makes BigQuery unique is its ability to directly query data in Cloud Storage without needing to move it. This separation of storage and compute is a core principle, offering flexibility and cost savings.

4 of 6
Knowledge Catalog

As your data grows, managing it can become a significant challenge. Knowledge Catalog provides an intelligent data fabric that allows you to discover, manage, monitor, govern, and describe your data across your entire lakehouse.

For Cymbal, Knowledge Catalog can automatically catalog the data in their Cloud Storage buckets, making it easily searchable for their data analysts and scientists. It also helps enforce data quality rules and security policies, ensuring that sensitive customer information is protected.

5 of 6
AlloyDB for PostgreSQL

While the lakehouse is excellent for analytical workloads, many applications still rely on transactional databases. AlloyDB is a fully managed, PostgreSQL-compatible database service that offers superior performance and availability.

In Cymbal's architecture, AlloyDB could power their e-commerce platform's backend, handling real-time order processing and customer account management. The data from AlloyDB can then be easily integrated into the lakehouse for broader analytics via federated queries.

6 of 6
Apache Iceberg

This is an open-source table format that brings the reliability and performance of a traditional database to your data lake. By using Iceberg with BigQuery and Cloud Storage, you can perform efficient updates and deletes on your data, a capability that was traditionally difficult in data lakes.

## [recovered_document] document: 631468
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `ca6275d451d71e7f` | Provenance: `recovered_local_resource`

This is crucial for Cymbal when they need to update product information or manage customer data privacy requests.

CONTINUE

## [rise_deep_observation] Observación: 631468
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `5b521eb24c6ffa55` | Provenance: `visible_rise_state_not_full_coverage`

# Review and best practices

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631468
Identificador Rise: `uL1SZPm4RqR4iIyC8fHKX2BtaN1BWrrV`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `ZsMnApNj26I5RJhROAjz4Fn9vDHVTAlX`

Building a modern lakehouse on Google Cloud

For a long time, companies relied on two separate systems: data warehouses for structured data analysis and data lakes for storing vast amounts of raw, unstructured data. This created silos, making it difficult to get a complete picture and often leading to data duplication.

The lakehouse architecture emerged as a solution, combining the best of both worlds into a single, unified platform.

## Bloque `_PWBVbKpQ97WrJLxIVQ4XDPrbap_EEuL`

*(sin texto visible)*

## Bloque `6lw1SlApYvmiEtHWTFDPtlUNFPo-4_av`

This lesson will review building a modern lakehouse on Google Cloud by leveraging its powerful, open-source-based services.

## Bloque `UyoKn3qD-6JWMU3_uNItx6mokGhrc-Jk`

*(sin texto visible)*

## Bloque `tLKoFOw63R_Ya9uWH_gDOA2TqrjScg1P`

Cymbal deals with a massive amount of data every day. From customer clicks on their website and mobile app to supplier inventory feeds and sales transactions, the data comes in various formats. A lakehouse architecture allows Cymbal to bring all this data together for powerful analytics and, increasingly, for building innovative AI-powered customer experiences.

## Bloque `cmfeenekt01wf3j7dvim64hwx`

1
2
3
4
5
1 of 6
Core components of a Google Cloud lakehouse

A robust and scalable lakehouse on Google Cloud is built on a foundation of several key services that work together seamlessly. Let's review what these are.

START
2 of 6
Cloud Storage

## [rise_deep_observation] Observación: 631468
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `793d1b9b71eb462e` | Provenance: `visible_rise_state_not_full_coverage`

This is the heart of your lakehouse, providing a highly scalable and cost-effective object storage service. Think of it as the foundational layer where all your data, in its raw and processed forms, resides.

For Cymbal, this means storing everything from website clickstream data in JSON format to product images, supplier inventory files in CSV or Parquet, and historical data in Iceberg format.

3 of 6
BigQuery

This powerful, serverless data warehouse acts as the analytics engine for your lakehouse. What makes BigQuery unique is its ability to directly query data in Cloud Storage without needing to move it. This separation of storage and compute is a core principle, offering flexibility and cost savings.

4 of 6
Knowledge Catalog

As your data grows, managing it can become a significant challenge. Knowledge Catalog provides an intelligent data fabric that allows you to discover, manage, monitor, govern, and describe your data across your entire lakehouse.

For Cymbal, Knowledge Catalog can automatically catalog the data in their Cloud Storage buckets, making it easily searchable for their data analysts and scientists. It also helps enforce data quality rules and security policies, ensuring that sensitive customer information is protected.

5 of 6
AlloyDB for PostgreSQL

While the lakehouse is excellent for analytical workloads, many applications still rely on transactional databases. AlloyDB is a fully managed, PostgreSQL-compatible database service that offers superior performance and availability.

In Cymbal's architecture, AlloyDB could power their e-commerce platform's backend, handling real-time order processing and customer account management. The data from AlloyDB can then be easily integrated into the lakehouse for broader analytics via federated queries.

## [rise_deep_observation] Observación: 631468
Source: https://www.skills.google/paths/16/course_templates/54/documents/631468
ID: `686d3f8c7f514e1d` | Provenance: `visible_rise_state_not_full_coverage`

6 of 6
Apache Iceberg

This is an open-source table format that brings the reliability and performance of a traditional database to your data lake. By using Iceberg with BigQuery and Cloud Storage, you can perform efficient updates and deletes on your data, a capability that was traditionally difficult in data lakes.

This is crucial for Cymbal when they need to update product information or manage customer data privacy requests.

## Bloque `cmfef71jm02fb3j7dz3jv2ipl`

CONTINUE

Imagen visible: `images/104448619d062089.png`
Descripción:

