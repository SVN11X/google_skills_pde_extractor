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
