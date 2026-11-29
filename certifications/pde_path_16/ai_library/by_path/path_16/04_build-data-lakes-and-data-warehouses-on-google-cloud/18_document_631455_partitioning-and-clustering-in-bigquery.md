# Partitioning and clustering in BigQuery

- Module: Build Data Lakes and Data Warehouses on Google Cloud (`course_templates_54`)
- Submodule: `document_631455` (kind: `document`, order: 18)
- Chunks: 8 | Kinds: page, recovered_document, rise_deep_observation
- Sources: https://www.skills.google/paths/16/course_templates/54/documents/631455

## [page] Modernizing Data Warehouses with BigQuery and Lakehouse - Partitioning and clustering in BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `22c2b0b7e426a070` | Provenance: `extracted_page`

# Modernizing Data Warehouses with BigQuery and Lakehouse - Partitioning and clustering in BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/54/documents/631455

Download document

Previous

Next

## [recovered_document] document: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `1f9cc2f78e9df051` | Provenance: `recovered_local_resource`

## Partitioning and clustering in BigQuery

Partitioning and clustering in BigQuery

Now that you understand the basics of BigQuery, you'll learn how to make it even more efficient. For a company like Cymbal, with massive datasets, running queries that scan every single piece of data can become slow and expensive, even for BigQuery. You can optimize this with two powerful techniques: partitioning and clustering.

Partitioning

Partitioning is like adding dividers to a filing cabinet. Instead of one giant drawer, you have separate sections for each year, month, or day. In BigQuery, you can partition a table based on a date or an integer column.

Let’s examine some dummy sales data from Cymbal at a small scale.

Dummy sales transactions table (Cymbal)

transaction_date

customer_id

product_category

sales_amount

2025-08-01

CUST002

Headsets

52

2025-08-01

CUST002

Keyboards

186

2025-08-01

CUST003

Headsets

465

2025-08-01

CUST005

Headsets

57

2025-08-02

CUST003

Shoes

413

…

…

…

…

Partitioned views by transaction_date

Partition: 2025-08-01

transaction_date

customer_id

product_category

sales_amount

2025-08-01

CUST002

Headsets

52

2025-08-01

CUST002

Keyboards

186

2025-08-01

CUST003

Headsets

465

2025-08-01

CUST005

Headsets

57

Partition: 2025-08-02

transaction_date

customer_id

product_category

sales_amount

2025-08-02

CUST003

Shoes

413

2025-08-02

CUST002

Headsets

118

2025-08-02

CUST004

Consoles

455

When you run a query that filters by a specific date range, like for sales from last week, BigQuery knows it only needs to scan the partitions for those specific days. It completely ignores all the other partitions, which drastically reduces the amount of data scanned. This makes your queries faster and cheaper.

## [recovered_document] document: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `1e8c545e4e5fd7fd` | Provenance: `recovered_local_resource`

Watch the video below for a practical demonstration of partitioning.

Play video
Transcript
CONTINUE

## [rise_deep_observation] Observación: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `5f7e236d59febb03` | Provenance: `visible_rise_state_not_full_coverage`

# Partitioning and clustering in BigQuery

Lección de origen: https://www.skills.google/paths/16/course_templates/54/documents/631455
Identificador Rise: `4LWLMg0cKQMOhEKMkVZ_XkvIMe-M0IdV`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `fL5qJzbq06AbIX3-Hxh3nBJl_sGG3dx7`

Now that you understand the basics of BigQuery, you'll learn how to make it even more efficient. For a company like Cymbal, with massive datasets, running queries that scan every single piece of data can become slow and expensive, even for BigQuery. You can optimize this with two powerful techniques: partitioning and clustering.

## Bloque `q4DKncv1nbHuNDkDanrp8WFNjhKy5Smh`

*(sin texto visible)*

## Bloque `2WaOAlK_2PhVTgGXYOh2rTDc2mhy7gQh`

Partitioning

Partitioning is like adding dividers to a filing cabinet. Instead of one giant drawer, you have separate sections for each year, month, or day. In BigQuery, you can partition a table based on a date or an integer column.

Let’s examine some dummy sales data from Cymbal at a small scale.

## Bloque `cmf3olr4d007q3j7h1ss6axll`

Dummy sales transactions table (Cymbal)

transaction_date

customer_id

product_category

sales_amount

2025-08-01

CUST002

Headsets

52

2025-08-01

CUST002

Keyboards

186

2025-08-01

CUST003

Headsets

465

2025-08-01

CUST005

Headsets

57

2025-08-02

CUST003

Shoes

413

…

…

…

…

## Bloque `cmf3on49y008s3j7hixdnwh9s`

Partitioned views by transaction_date

Partition: 2025-08-01

transaction_date

customer_id

product_category

sales_amount

2025-08-01

CUST002

Headsets

52

2025-08-01

CUST002

Keyboards

186

2025-08-01

CUST003

Headsets

465

2025-08-01

CUST005

Headsets

57

## Bloque `cmf3or0oj00a33j7hbtha7jqf`

Partition: 2025-08-02

transaction_date

## [rise_deep_observation] Observación: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `0f405a51023cced7` | Provenance: `visible_rise_state_not_full_coverage`

customer_id

product_category

sales_amount

2025-08-02

CUST003

Shoes

413

2025-08-02

CUST002

Headsets

118

2025-08-02

CUST004

Consoles

455

## Bloque `cmf2efhpt006r3j7dd0doq9np`

When you run a query that filters by a specific date range, like for sales from last week, BigQuery knows it only needs to scan the partitions for those specific days. It completely ignores all the other partitions, which drastically reduces the amount of data scanned. This makes your queries faster and cheaper.

## Bloque `cmg0p24ah015m347elaenj76y`

Watch the video below for a practical demonstration of partitioning.

## Bloque `cmg0iphn101iw347e9klurrkc`

Play video

## Bloque `cmg0qt68j01vj347e187fjtbt`

Transcript

### Estado visible: Transcript

Transcript

## [rise_deep_observation] Observación: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `f3fd83790fa7bc67` | Provenance: `visible_rise_state_not_full_coverage`

In this demo, we're going to examine the difference in resources consumed between querying a partitioned and a nonpartitioned table. I prepared, ahead of time, two different tables that are based upon Wikipedia page views, and they are identical in every way. Same columns, same number of rows, same amount of data. The only difference between them is one is partitioned on the date and the other one is nonpartitioned. And in this query window, I have created two queries, and they are identical except one, the first one says unpartitioned_pageviews, my onPartition table. And the second one is from the partitioned page view, my partition table. So they are identical. We will be examining the results in the execution detail. After we get a result, we'll come back to the execution detail and review how they differ. Let's start. I will just highlight the first query so that we can run the single query. And we get our result of the number of page views for that particular date, which is not what we're concerned about. We're concerned about the execution details. When we examine the execution details, what we're going to be focusing on are really three different numbers.

## [rise_deep_observation] Observación: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `29d5b74fe30a329d` | Provenance: `visible_rise_state_not_full_coverage`

And They are the numbers here across the bottom in this chart, the first section of it. Elapsed time is just if you took a stopwatch, started it when I hit the run for the query, stopped it when the query finished, and that is elapsed time. So the clock time that ran. When we consider the slot time consumed, slots are the unit that the processing is done with in BigQuery, and this is the cumulative value of adding up each individual slot for how long it ran. It is essentially the amount of processor time it took to run across all of the different slots that were being used. And last is the bite shuffle. And bite shuffle is the amount of data that is moved from one set of processing slots to another slot as it's moving and putting together the different pieces of information from the distributed query. We can note here that it was 14 seconds of actual run time, but that was 7 hours and 16 minutes of slot time. So we actually ran, if we were running on a single processor, this would have been a seven hours and 16 minutes query. And finally, it shuffled 100 and a bit more of megabytes, so roughly 100 megabytes.

## [rise_deep_observation] Observación: 631455
Source: https://www.skills.google/paths/16/course_templates/54/documents/631455
ID: `52254bce90bb3de3` | Provenance: `visible_rise_state_not_full_coverage`

Let's go now and run the partitioned query. And again, query is identical. The difference is the table is partitioned and we have the results. But let's get back to our execution details that give us the information about how much resources it took to process this. We had 10 seconds of actual clock time. It definitely ran faster. And we only consumed 4 hours and 34 minutes of slot time. So much less processing, much less resources utilized, which would reduce your overall cost to run the query. And when we consider the bytes shuffled, we only shuffled just over 100 kilobytes as opposed to before it was just over 100 megabytes. You will note running the exact same queries against the exact same set of data, just having one of the tables partitioned, will give you a greatly reduced amount of utilization of resources, which does reduce your cost to run the queries, as well as giving you a greater speed in order to get the results back much.

## Bloque `88wNjIksuiEQEGxBABMJx9VJKfBHXq-W`

CONTINUE

Imagen visible: `images/104448619d062089.png`
Descripción:

Imagen visible: `images/b8f1bf6e7b9db6b5.jpg`
Descripción:

