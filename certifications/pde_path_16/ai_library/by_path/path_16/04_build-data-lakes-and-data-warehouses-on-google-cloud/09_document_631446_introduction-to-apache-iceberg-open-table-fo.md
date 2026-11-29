# Introduction to Apache Iceberg open table format

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631446` (kind: `document`, order: 9)
- Chunks: 4 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631446

## [page] Building a Data Lakehouse with Cloud Storage, Open Formats, and BigQuery - Introduction to Apache Iceberg open table format | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631446
ID: `41a35cc5c47ec924` | Provenance: `extracted_page`

# Building a Data Lakehouse with Cloud Storage, Open Formats, and BigQuery - Introduction to Apache Iceberg open table format | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631446

Download document

Previous

Next

## [recovered_document] document: 631446
Source: https://www.skills.google/paths/16/course_templates/54/documents/631446
ID: `96f8ac1c154a2482` | Provenance: `recovered_local_resource`

## Introduction to Apache Iceberg open table format

Introduction to Apache Iceberg open table format

While Cloud Storage is excellent for storing raw files, a data lakehouse needs a way to bring structure and performance to this data. This is where open table formats come into play, and Apache Iceberg is a leading example.

Imagine Cymbal has millions of customer orders stored as files in Cloud Storage. If they want to query these orders efficiently, for example, to find all orders placed in the last week by customers in a specific region, traditional file-based queries would be slow. They would have to scan every file to find the relevant information.

Apache Iceberg solves this by adding a layer of metadata and structure on top of the files in Cloud Storage. It does not move your data; it organizes and manages it, acting as an index and catalog for your data files.

What does Apache Iceberg provide?
Click on each tab below to find out more.

Schema evolution
Hidden partitioning
Time travel
Atomic transactions

By using Apache Iceberg with Cloud Storage, Cymbal can treat their collection of data files as performant, queryable tables, bringing the benefits of a data warehouse to their flexible data lake.

## [rise_deep_observation] Observación: 631446
Source: https://www.skills.google/paths/16/course_templates/54/documents/631446
ID: `d0a63a3780c06ff5` | Provenance: `visible_rise_state_not_full_coverage`

# Introduction to Apache Iceberg open table format

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631446
Identificador Rise: `hCtfvfFu3h20zK9HAkRKniuaM_bGJ14S`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `oeZ-AlifIsoxADnbZRFPGu_4qRH2Xfgk`

While Cloud Storage is excellent for storing raw files, a data lakehouse needs a way to bring structure and performance to this data. This is where open table formats come into play, and Apache Iceberg is a leading example.

## Bloque `GbTyc3E7ukplEc7FsLJHEYWm1xJ_nuwJ`

*(sin texto visible)*

## Bloque `5KGbi4ng-4Tfa6ck0rvHox7dWbc6lck0`

Imagine Cymbal has millions of customer orders stored as files in Cloud Storage. If they want to query these orders efficiently, for example, to find all orders placed in the last week by customers in a specific region, traditional file-based queries would be slow. They would have to scan every file to find the relevant information.

Apache Iceberg solves this by adding a layer of metadata and structure on top of the files in Cloud Storage. It does not move your data; it organizes and manages it, acting as an index and catalog for your data files.

## Bloque `cmf0ybdlk03h53j7hcyw2c965`

*(sin texto visible)*

## Bloque `NymfGUKUY2NeTtExUivQW8s0dnW1Nasn`

What does Apache Iceberg provide?
Click on each tab below to find out more.

## Bloque `cmer5k4kl012n3j7hkhwg81wr`

Schema evolution
Hidden partitioning
Time travel
Atomic transactions

### Estado visible: Schema evolution

Schema evolution

Cymbal's data requirements change constantly. Iceberg lets them evolve their data schemas, such as adding new columns or renaming existing ones, without disrupting existing data or applications.

## [rise_deep_observation] Observación: 631446
Source: https://www.skills.google/paths/16/course_templates/54/documents/631446
ID: `3e5179f7cb6cfcd7` | Provenance: `visible_rise_state_not_full_coverage`

Hidden partitioning
Time travel
Atomic transactions

### Estado visible: Hidden partitioning

Schema evolution
Hidden partitioning

Iceberg automatically manages how data is partitioned for efficient querying, which means Cymbal's analysts do not need to worry about the underlying file organization.

Time travel
Atomic transactions

### Estado visible: Time travel

Schema evolution
Hidden partitioning
Time travel

This feature allows Cymbal to query past versions of their data. If a report was run last month, they can reproduce the exact data state from that time, which is invaluable for auditing and debugging.

Atomic transactions

### Estado visible: Atomic transactions

Schema evolution
Hidden partitioning
Time travel
Atomic transactions

Iceberg enables reliable, concurrent operations on the data, ensuring that multiple processes can read and write to the same tables without data corruption.

## Bloque `huIrLrzMlPNywLnSWhL1PJif-Qi_BdFR`

By using Apache Iceberg with Cloud Storage, Cymbal can treat their collection of data files as performant, queryable tables, bringing the benefits of a data warehouse to their flexible data lake.

## Bloque `M4KACeUteExF_NbhtI1GEpbPLWMuLDi7`

*(sin texto visible)*

Imagen visible: `images/7c098b1725021303.png`
Descripción:

Imagen visible: `images/ea7491c06ba2f309.png`
Descripción:

