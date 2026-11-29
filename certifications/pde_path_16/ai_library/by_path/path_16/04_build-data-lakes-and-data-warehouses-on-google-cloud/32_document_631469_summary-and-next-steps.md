# Summary and next steps

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631469` (kind: `document`, order: 32)
- Chunks: 7 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631469

## [page] Course Summary - Summary and next steps | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `57ddb9e521085c2c` | Provenance: `extracted_page`

# Course Summary - Summary and next steps | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631469

Download document

Previous

Next

## [recovered_document] document: 631469
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `4812b3e298a1bc57` | Provenance: `recovered_local_resource`

## Summary and next steps

Summary and next steps

Congratulations on completing the course on building data lakehouses on Google Cloud!

This summary serves as a comprehensive review, reinforcing the foundational concepts and practical tools you've learned throughout the modules. You now have a solid understanding of how Google Cloud services come together to form a modern, efficient, and scalable data architecture.

A data lakehouse on Google Cloud unifies the strengths of data lakes and data warehouses, combining the flexibility and low cost of a data lake with the speed and management features of a data warehouse. This creates a single, unified platform for traditional Business Intelligence (BI), modern data science, and AI workloads, eliminating data duplication. This approach effectively breaks down data silos, enabling comprehensive analysis of diverse data types that were previously difficult to combine.

Expand each accordion tab to review a summary of each key components enabling this architecture.

Cloud Storage
Apache Iceberg
BigQuery
Lakehouse
Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

This architecture provides reduced data redundancy, unified governance, broken data silos, and improved flexibility and scalability.

The medallion architecture (Bronze for raw data, Silver for cleansed and conformed data, Gold for curated and aggregated data) is a common pattern for organizing data flow, emphasizing open standards to avoid vendor lock-in and promoting cost optimization through efficient query design and appropriate storage class selection.

## [recovered_document] document: 631469
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `cc318c9697a235ad` | Provenance: `recovered_local_resource`

By mastering these concepts and leveraging Google Cloud's robust suite of services, you are now well-equipped to modernize your organization's data environment. You can confidently build scalable, flexible, and secure data lakehouses that unify diverse data, break down silos, and enable advanced analytics and AI, ultimately delivering meaningful and transformative results for your business.

Thank you for participating!

To continue your journey learning about and to use the products of Google Cloud check out more of our training resources available at https://skills.google
(opens in a new tab)
 or visit one of our authorized training partners.

## [rise_deep_observation] Observación: 631469
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `54f0e3a1cfdda17f` | Provenance: `visible_rise_state_not_full_coverage`

# Summary and next steps

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631469
Identificador Rise: `LdOZpyEbHPrWwhRfQpAJIrVgAg0hRUvk`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmfgjjtqm003407glbnen4wm2`

*(sin texto visible)*

## Bloque `cmfgjzbqi01en3j7hojx3euf5`

Congratulations on completing the course on building data lakehouses on Google Cloud!

## Bloque `PZpVII_tKtehBylK6RgKVa8DLktbCvlr`

This summary serves as a comprehensive review, reinforcing the foundational concepts and practical tools you've learned throughout the modules. You now have a solid understanding of how Google Cloud services come together to form a modern, efficient, and scalable data architecture.

## Bloque `MusgSKKB0EzUQaBPVqgIInpHrrsDI0oR`

*(sin texto visible)*

## Bloque `O4bUM7JAmMzKnaBAXgd_ahYmIoO7YZ54`

A data lakehouse on Google Cloud unifies the strengths of data lakes and data warehouses, combining the flexibility and low cost of a data lake with the speed and management features of a data warehouse. This creates a single, unified platform for traditional Business Intelligence (BI), modern data science, and AI workloads, eliminating data duplication. This approach effectively breaks down data silos, enabling comprehensive analysis of diverse data types that were previously difficult to combine.

## Bloque `BQIZavMfFPRvhGXqB8IXhnhEZitC-rSc`

*(sin texto visible)*

## Bloque `y2iAkj7mgFGBDr3daG-czBfUxMr2wEqu`

Expand each accordion tab to review a summary of each key components enabling this architecture.

## Bloque `cmfgjoy2000jy3j7hkxjal50p`

Cloud Storage
Apache Iceberg
BigQuery
Lakehouse
Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

## [rise_deep_observation] Observación: 631469
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `bf40a498e4aff5ce` | Provenance: `visible_rise_state_not_full_coverage`

### Estado visible: Cloud Storage

Cloud Storage

This is the foundational, cost-effective object storage for all raw data, including structured, semi-structured, unstructured, and multimodal formats. It supports "schema-on-read," allowing immediate data ingestion without predefined structure.

Apache Iceberg
BigQuery
Lakehouse
Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

### Estado visible: Apache Iceberg

Cloud Storage
Apache Iceberg

An open table format that adds structure and performance to data residing in Cloud Storage. It organizes data files into queryable tables, offering critical features like schema evolution (adapting to changing data requirements), hidden partitioning (automatic data organization for efficient querying), time travel (querying past data versions for auditing), and atomic transactions (reliable concurrent operations).

BigQuery
Lakehouse
Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

### Estado visible: BigQuery

Cloud Storage
Apache Iceberg
BigQuery

Google's fully managed, serverless enterprise-grade data warehouse, serving as the central analytics and query engine. Its architecture separates storage from compute, enabling independent scaling and fast querying via the Dremel engine. Through Lakehouse technology, BigQuery can directly query open-format data (like Apache Iceberg tables) in Google Cloud or other clouds, applying BigQuery's powerful optimizations such as partitioning and clustering by leveraging Iceberg's metadata.

Lakehouse
Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

### Estado visible: Lakehouse

Cloud Storage
Apache Iceberg
BigQuery
Lakehouse

## [rise_deep_observation] Observación: 631469
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `e3b681207f266a86` | Provenance: `visible_rise_state_not_full_coverage`

Lakehouse centralizes governance, extending BigQuery's fine-grained security (e.g., row-level and column-level security) to data stored in Cloud Storage. BigQuery can also query its own native optimized storage for "hot" datasets and external operational databases like AlloyDB for PostgreSQL via federated queries, seamlessly linking real-time and historical data without movement.

Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

### Estado visible: Knowledge Catalog

Cloud Storage
Apache Iceberg
BigQuery
Lakehouse
Knowledge Catalog

A unified data fabric and centralized metadata hub for discovering, managing, monitoring, and governing data across the entire lakehouse, ensuring data quality and consistency.

Sensitive Data Protection
BigQuery ML and Agent Platform

### Estado visible: Sensitive Data Protection

Cloud Storage
Apache Iceberg
BigQuery
Lakehouse
Knowledge Catalog
Sensitive Data Protection

Automates the discovery, classification, and protection of sensitive data (e.g., Personally Identifiable Information (PII) like email addresses, phone numbers, or credit card numbers) using techniques like masking, tokenization, or redaction.

BigQuery ML and Agent Platform

### Estado visible: BigQuery ML and Agent Platform

Cloud Storage
Apache Iceberg
BigQuery
Lakehouse
Knowledge Catalog
Sensitive Data Protection
BigQuery ML and Agent Platform

Enable advanced analytics and machine learning directly on lakehouse data. BigQuery ML allows data analysts to build and deploy ML models using familiar SQL queries, while Agent Platform provides a comprehensive platform for more complex custom models and MLOps, seamlessly integrated with BigQuery data.

## Bloque `cmfgjw1rh00yl3j7h0mn0fae4`

## [rise_deep_observation] Observación: 631469
Source: https://www.skills.google/paths/16/course_templates/54/documents/631469
ID: `b654d0768f237d79` | Provenance: `visible_rise_state_not_full_coverage`

This architecture provides reduced data redundancy, unified governance, broken data silos, and improved flexibility and scalability.

## Bloque `Y3EDiUKQD1PdFQYdAp9DTxVKW2x9PiZr`

*(sin texto visible)*

## Bloque `cmfgjwv0d058007mcbdmp2p1z`

The medallion architecture (Bronze for raw data, Silver for cleansed and conformed data, Gold for curated and aggregated data) is a common pattern for organizing data flow, emphasizing open standards to avoid vendor lock-in and promoting cost optimization through efficient query design and appropriate storage class selection.

## Bloque `cmfgjwv0d058107mc7mlt73ke`

*(sin texto visible)*

## Bloque `cmfgjwv0d058207mc7bgn8xo6`

By mastering these concepts and leveraging Google Cloud's robust suite of services, you are now well-equipped to modernize your organization's data environment. You can confidently build scalable, flexible, and secure data lakehouses that unify diverse data, break down silos, and enable advanced analytics and AI, ultimately delivering meaningful and transformative results for your business.

## Bloque `cmfgjwv0d058307mc45iuggq8`

*(sin texto visible)*

## Bloque `cmfgjwv0d058407mccvwog1k3`

Thank you for participating!

## Bloque `cmfgjwv0d058507mchxl92x33`

To continue your journey learning about and to use the products of Google Cloud check out more of our training resources available at https://skills.google
(opens in a new tab)
 or visit one of our authorized training partners.

Imagen visible: `images/f7dd50f5665cc03b.png`
Descripción:

Imagen visible: `images/104448619d062089.png`
Descripción:

Imagen visible: `images/b94034a2e89ea9aa.png`
Descripción:

Imagen visible: `images/7c098b1725021303.png`
Descripción:

