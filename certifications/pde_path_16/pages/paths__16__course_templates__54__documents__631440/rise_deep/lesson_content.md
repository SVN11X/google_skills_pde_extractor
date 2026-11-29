# The classics: Data lakes and data warehouses

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631440
Identificador Rise: `z8jPuQbOVo6ZEEPf16a-F1NJKPDRD9x1`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `cmev9asu401d43j7gy0fecpc5`

For years, organizations have relied on two primary methods for large-scale data storage: data lakes and data warehouses.

## Bloque `dNMzhyOh5PaoSCQZInIA3jtNqeKIhs9Y`

They serve different purposes and are optimized for different kinds of data and workloads. To understand them, let's consider the example of Cymbal, a major e-commerce company.

## Bloque `cmeq9rgt3016h3j7hkywm00or`

*(sin texto visible)*

## Bloque `cmfkxr80u02oh347etxxnk3xo`

*(sin texto visible)*

## Bloque `_BjrOno8hUKI02UpZ0hqnuPEAwK6NGO6`

Data lakes

Think of a data lake as a vast reservoir of data. It stores enormous amounts of raw data in its native format. You can pour any kind of data into it; structured, semi-structured, and unstructured.

## Bloque `cmeq9ouq301213j7hqccch0g1`

For Cymbal, this means storing:

## Bloque `jFp1bxLX6kRD5MzDtG-87UMPIlRAbV4j`

1

Structured data, like transaction tables from its sales database.

2

Semi-structured data, like JSON logs from its web servers.

3

Unstructured data, like customer-submitted product images, videos, and text reviews.

## Bloque `cmevfvgw402hp3j7g50jy8w7w`

*(sin texto visible)*

## Bloque `cmeq9mwlx00va3j7hidsuuqfx`

Data lakes are created on the premise of "store everything now, figure out how to use it later." With this approach, you apply a structure to the data when you read it (schema-on-read), not when you store it.

This makes data lakes ideal for data exploration, machine learning, and big data processing. Cymbal's data scientists, for example, need access to original, unaltered clickstream data to build a new recommendation engine.

## Bloque `2go_EndyTRDdP1KJYLB4JORg5cKdyRxO`

What are the advantages of data lakes?

## Bloque `cmeq9vmby01hw3j7heke8r25o`

1

Flexibility: Stores all data types.

2

Agility: Fast to ingest data.

3

Scalability: Can grow to exabyte scale.

4

Cost-effectiveness: Uses low-cost object storage.

5

Support for advanced analytics: Ideal for AI/ML model training.

## Bloque `cmeq9xlpa01kv3j7hn3awuwsd`

What are the disadvantages of data lakes?

## Bloque `cmeq9y2xp01mc3j7ht6gp606z`

1

Risk of becoming a "data swamp": Without proper governance, it can become a disorganized collection of unusable data.

2

Management complexity: Requires significant overhead to maintain.

3

Time-consuming analysis: Data often needs to be cleaned and wrangled before it is usable.

4

Security risks: Raw data formats can increase security and compliance risks.

## Bloque `cmeqa1z8301sf3j7ho9accdel`

CONTINUE

Imagen visible: `images/52d7a5fb02ae29d3.png`
Descripción: 

Imagen visible: `images/ff709f4d7d7a1391.png`
Descripción: 

Imagen visible: `images/64c366864aff7055.png`
Descripción: 
