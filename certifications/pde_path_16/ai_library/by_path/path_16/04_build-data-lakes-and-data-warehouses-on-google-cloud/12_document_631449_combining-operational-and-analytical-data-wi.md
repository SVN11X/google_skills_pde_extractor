# Combining operational and analytical data with federated queries

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631449` (kind: `document`, order: 12)
- Chunks: 3 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631449

## [page] Building a Data Lakehouse with Cloud Storage, Open Formats, and BigQuery - Combining operational and analytical data with federated queries | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631449
ID: `e20eebb5ee2853ec` | Provenance: `extracted_page`

# Building a Data Lakehouse with Cloud Storage, Open Formats, and BigQuery - Combining operational and analytical data with federated queries | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631449

Download document

Previous

Next

## [recovered_document] document: 631449
Source: https://www.skills.google/paths/16/course_templates/54/documents/631449
ID: `095a3664afeaefa1` | Provenance: `recovered_local_resource`

## Combining operational and analytical data with federated queries

Combining operational and analytical data with federated queries

BigQuery's capabilities extend beyond the lakehouse through federated queries.

This feature allows Cymbal to query data in external systems, like their operational AlloyDB database, in real time without moving or copying it into BigQuery. This creates a bridge between their live operational data and their historical analytical data.

Here is how Cymbal would combine real-time inventory data from AlloyDB with historical sales data from their Iceberg tables:

1

First, a data administrator creates a secure connection resource in BigQuery. This connection contains the credentials and configuration details to allow BigQuery to communicate with Cymbal's AlloyDB instance. This is a one-time setup.

2

To access the AlloyDB data, an analyst uses the EXTERNAL_QUERY SQL function within a BigQuery query. This function takes two arguments: the connection ID and the query to be executed on the AlloyDB database.

## [rise_deep_observation] Observación: 631449
Source: https://www.skills.google/paths/16/course_templates/54/documents/631449
ID: `16b9e036c7dbe4bb` | Provenance: `visible_rise_state_not_full_coverage`

# Combining operational and analytical data with federated queries

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631449
Identificador Rise: `Hv8xGbNBNewgVqyj5UEn1JJjMaFRd6vp`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmf0ytln804ar3j7hkbmlyv1b`

BigQuery's capabilities extend beyond the lakehouse through federated queries.

## Bloque `CHa_VCP_mmnmcHoH7lzLgcuRsIDXkHih`

This feature allows Cymbal to query data in external systems, like their operational AlloyDB database, in real time without moving or copying it into BigQuery. This creates a bridge between their live operational data and their historical analytical data.

## Bloque `eYs4nYfk6j7a5elSFqJMsazGF-8iuY8l`

*(sin texto visible)*

## Bloque `r9RCBNDCkj1FhsQqU5HhUHNFzZKGsFP-`

Here is how Cymbal would combine real-time inventory data from AlloyDB with historical sales data from their Iceberg tables:

## Bloque `cmesfitjp02va3j7her1kgtsh`

1

First, a data administrator creates a secure connection resource in BigQuery. This connection contains the credentials and configuration details to allow BigQuery to communicate with Cymbal's AlloyDB instance. This is a one-time setup.

2

To access the AlloyDB data, an analyst uses the EXTERNAL_QUERY SQL function within a BigQuery query. This function takes two arguments: the connection ID and the query to be executed on the AlloyDB database.

Imagen visible: `images/4add80f56117ff10.png`
Descripción:

