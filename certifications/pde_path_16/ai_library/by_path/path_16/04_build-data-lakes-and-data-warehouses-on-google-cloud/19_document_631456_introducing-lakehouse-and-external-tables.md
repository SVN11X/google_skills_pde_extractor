# Introducing Lakehouse and external tables

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631456` (kind: `document`, order: 19)
- Chunks: 7 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631456

## [page] Modernizing Data Warehouses with BigQuery and Lakehouse - Introducing Lakehouse and external tables | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `1d53b23c3cf209cc` | Provenance: `extracted_page`

# Modernizing Data Warehouses with BigQuery and Lakehouse - Introducing Lakehouse and external tables | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631456

Download document

Previous

Next

## [recovered_document] document: 631456
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `57f050e7e844dc9f` | Provenance: `recovered_local_resource`

## Introducing Lakehouse and external tables

Introducing Lakehouse and external tables

In previous lessons, you learned how BigQuery acts as a highly scalable and efficient cornerstone for your modern data warehouse. But the reality for most enterprises, including our example company Cymbal, is that valuable data exists in many places and formats.

Data warehouse vs. data lake

Historically, enterprise data was managed in two distinct ways: the data warehouse - the traditional standard for decades - perfect for structured, curated data used for business intelligence, and the data lake, emerging around 2010 as low-cost repository for storing vast amounts of raw data in any format.

This separation, while logical, often leads to significant challenges. It creates data silos, making it difficult to analyze different types of data together. It requires building complex ETL pipelines to move and duplicate data from the lake to the warehouse, which introduces latency and increases costs. It also complicates data governance, as you have to manage security and access policies across two different systems. To solve these problems, a new architectural pattern has emerged: the lakehouse.

Lakehouse architecture

A lakehouse architecture combines the key benefits of both worlds: the low-cost, flexible storage of a data lake with the powerful querying, transaction management, and governance features of a data warehouse, all within a single, unified system. On Google Cloud, the service that makes this powerful architecture a reality is Lakehouse.

Lakehouse and external tables

## [recovered_document] document: 631456
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `232ec21170e9c0d9` | Provenance: `recovered_local_resource`

Lakehouse acts as a storage engine and connector that allows you to extend the capabilities of BigQuery to your data in object storage, like Cloud Storage. Lakehouse lets you create tables in BigQuery that do not hold the data themselves but instead point to the data files living in your data lake. These are called external tables.

Let's consider how Cymbal can use this.

Cymbal's data science team stores raw, semi-structured web server log files in JSON format in a Cloud Storage bucket. To analyze this clickstream data, they would historically need a complex data pipeline to parse and load the data into BigQuery.

With Lakehouse, the process is much simpler. You can create a Lakehouse external table directly on top of the JSON files in Cloud Storage. Now, you can use the familiar BigQuery SQL interface to query this clickstream data instantly, as if it were a native BigQuery table.

You can even join this external table with a native BigQuery sales table to discover correlations between website behavior and purchasing habits, without ever moving or duplicating data.

Governance and security

One of the most powerful features of Lakehouse is how it centralizes governance and security. You can apply fine-grained security controls, including row-level and column-level security, directly on the Lakehouse tables within BigQuery. This is enabled through access delegation.

## [recovered_document] document: 631456
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `62b199d45eafd189` | Provenance: `recovered_local_resource`

When you create a Lakehouse table, you associate it with a service account that has permission to read the underlying data in Cloud Storage. The end-user querying the table only needs permission on the BigQuery table, not on the Cloud Storage bucket. This means Cymbal's governance team can grant a marketing analyst access to query only specific columns, like product_page_url and timestamp, while masking sensitive PII columns like ip_address. The analyst gets the data they need, but can never bypass BigQuery security controls to access the raw files in the lake.

CONTINUE

## [rise_deep_observation] Observación: 631456
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `278cefbc8b7c0dc5` | Provenance: `visible_rise_state_not_full_coverage`

# Introducing Lakehouse and external tables

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631456
Identificador Rise: `rbqqzD2eRBcswMaS1gi0-lak-oHw4w03`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf41vwl905r207hd0zcg5fah`

In previous lessons, you learned how BigQuery acts as a highly scalable and efficient cornerstone for your modern data warehouse. But the reality for most enterprises, including our example company Cymbal, is that valuable data exists in many places and formats.

## Bloque `cmf41vwl905r307hd7gnccm2o`

*(sin texto visible)*

## Bloque `cmf41vwl905r407hd3uqt2kiz`

Data warehouse vs. data lake

Historically, enterprise data was managed in two distinct ways: the data warehouse - the traditional standard for decades - perfect for structured, curated data used for business intelligence, and the data lake, emerging around 2010 as low-cost repository for storing vast amounts of raw data in any format.

This separation, while logical, often leads to significant challenges. It creates data silos, making it difficult to analyze different types of data together. It requires building complex ETL pipelines to move and duplicate data from the lake to the warehouse, which introduces latency and increases costs. It also complicates data governance, as you have to manage security and access policies across two different systems. To solve these problems, a new architectural pattern has emerged: the lakehouse.

## Bloque `cmf41vwl905r507hd76l2gltn`

*(sin texto visible)*

## Bloque `cmf41vwl905r707hdernrancu`

Lakehouse architecture

## [rise_deep_observation] Observación: 631456
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `ee0481470b1b254a` | Provenance: `visible_rise_state_not_full_coverage`

A lakehouse architecture combines the key benefits of both worlds: the low-cost, flexible storage of a data lake with the powerful querying, transaction management, and governance features of a data warehouse, all within a single, unified system. On Google Cloud, the service that makes this powerful architecture a reality is Lakehouse.

## Bloque `cmf41vwl905r807hd82ai4yxf`

*(sin texto visible)*

## Bloque `cmf41vwl905ra07hd67mgernh`

Lakehouse and external tables

Lakehouse acts as a storage engine and connector that allows you to extend the capabilities of BigQuery to your data in object storage, like Cloud Storage. Lakehouse lets you create tables in BigQuery that do not hold the data themselves but instead point to the data files living in your data lake. These are called external tables.

## Bloque `cmf41vw89003k07bj2hezchhb`

*(sin texto visible)*

## Bloque `cmf4f17ye01p207l586eu8u3m`

Let's consider how Cymbal can use this.

## Bloque `cmf4f35j1008a3j7dz56u5fwa`

Cymbal's data science team stores raw, semi-structured web server log files in JSON format in a Cloud Storage bucket. To analyze this clickstream data, they would historically need a complex data pipeline to parse and load the data into BigQuery.

With Lakehouse, the process is much simpler. You can create a Lakehouse external table directly on top of the JSON files in Cloud Storage. Now, you can use the familiar BigQuery SQL interface to query this clickstream data instantly, as if it were a native BigQuery table.

You can even join this external table with a native BigQuery sales table to discover correlations between website behavior and purchasing habits, without ever moving or duplicating data.

## Bloque `cmf4f7p3x00s83j7dcibdhsil`

*(sin texto visible)*

## Bloque `cmf4fjo2s018k3j7d78z2zxz9`

## [rise_deep_observation] Observación: 631456
Source: https://www.skills.google/paths/16/course_templates/54/documents/631456
ID: `0c34b8c287941915` | Provenance: `visible_rise_state_not_full_coverage`

Governance and security

One of the most powerful features of Lakehouse is how it centralizes governance and security. You can apply fine-grained security controls, including row-level and column-level security, directly on the Lakehouse tables within BigQuery. This is enabled through access delegation.

## Bloque `cmf4fk0ti019b3j7d3zxihg1p`

*(sin texto visible)*

## Bloque `cmf4fle2401a33j7d6fnjj98b`

When you create a Lakehouse table, you associate it with a service account that has permission to read the underlying data in Cloud Storage. The end-user querying the table only needs permission on the BigQuery table, not on the Cloud Storage bucket. This means Cymbal's governance team can grant a marketing analyst access to query only specific columns, like product_page_url and timestamp, while masking sensitive PII columns like ip_address. The analyst gets the data they need, but can never bypass BigQuery security controls to access the raw files in the lake.

## Bloque `cmf4f17re003808e8aakdde2s`

*(sin texto visible)*

## Bloque `cmf4fmv6201bf3j7dy1zf37qc`

CONTINUE

Imagen visible: `images/b94034a2e89ea9aa.png`
Descripción:

Imagen visible: `images/7c098b1725021303.png`
Descripción:

Imagen visible: `images/5f06efcacb79f264.png`
Descripción:

Imagen visible: `images/1cab136f5c35ee63.png`
Descripción:

Imagen visible: `images/1d32bb6bd3d12f6d.png`
Descripción:

Imagen visible: `images/104448619d062089.png`
Descripción:

