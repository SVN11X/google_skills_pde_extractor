# BigQuery pricing

Origen: https://cloud.google.com/bigquery/pricing?hl=en

## BigQuery pricing

BigQuery is a serverless data analytics platform. You don't need to provision individual instances or virtual machines to use BigQuery. Instead, BigQuery automatically allocates computing resources as you need them. You can also reserve compute capacity ahead of time in the form of slots, which represent virtual CPUs. The pricing structure of BigQuery reflects this design.

### Overview of BigQuery pricing

BigQuery pricing has two main components:

- [Compute pricing](/bigquery/pricing#compute-pricing-models) is the cost to process queries, including SQL queries, user-defined functions, scripts, and certain data manipulation language (DML) and data definition language (DDL) statements.
- [Storage pricing](/bigquery/pricing#storage-pricing) is the cost to store data that you load into BigQuery.

BigQuery charges for other operations, including using [BigQuery Omni](/bigquery/pricing#bigquery-omni-pricing), [BigQuery ML](/bigquery/pricing#bigquery-ml-pricing), [BI Engine](/bigquery/pricing#bi-engine-pricing), and streaming [reads](/bigquery/pricing#data-extraction-pricing) and [writes](/bigquery/pricing#data-ingestion-pricing).

In addition, BigQuery has [free operations](/bigquery/pricing#free-operations) and a [free usage tier](/bigquery/pricing#free-usage-tier).

Every project that you create has a billing account attached to it. Any charges incurred by BigQuery jobs run in the project are billed to the attached billing account. BigQuery storage charges are also billed to the attached billing account. You can view BigQuery costs and trends by using the Cloud Billing reports page in the Google Cloud console.

**Key Point:** Pricing models apply to accounts, not individual projects, unless otherwise specified.

### Compute pricing models

BigQuery offers a choice of two compute pricing models for running queries:

- [On-demand pricing](/bigquery/pricing#on-demand-compute-pricing) (per TiB). With this pricing model, you are charged for the number of bytes processed by each query. The first 1 TiB of query data processed per month is free.
- [Capacity pricing](/bigquery/pricing#capacity-compute-pricing) (per slot-hour). With this pricing model, you are charged for compute capacity used to run queries, measured in slots (virtual CPUs) over time. This model takes advantage of [BigQuery editions](https://cloud.google.com/bigquery/docs/editions-intro). You can use the BigQuery autoscaler or purchase slot commitments, which are dedicated capacity that is always available for your workloads, at a lower price.

For more information about which pricing to choose for your workloads, see [Workload management using Reservations](https://cloud.google.com/bigquery/docs/reservations-workload-management).

### Gemini in BigQuery pricing

See [Gemini in BigQuery Pricing Overview](https://cloud.google.com/products/gemini/pricing#gemini-in-bigquery-pricing) for information about pricing for Gemini in BigQuery.

## On-demand compute pricing

By default, queries are billed using the on-demand (per TiB) pricing model, where you pay for the data scanned by your queries.

With on-demand pricing, you will generally have access to up to 2,000 concurrent slots, shared among all queries in a single project. Periodically, BigQuery will temporarily burst beyond this limit to accelerate smaller queries. In addition, you might have fewer slots available if there is a high amount of contention for capacity in a specific location.

On-demand (per TiB) query pricing is as follows:

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Operation | Price (USD) | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Queries (on-demand) | 0 tebibyte to 1 tebibyte  Free per 1 month / account  1 tebibyte and above  $6.25 / 1 tebibyte, per 1 month / account | The first 1 TiB per month is free. |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Pricing details

Note the following regarding on-demand (per TiB) query charges:

- BigQuery uses a [columnar data structure](https://en.wikipedia.org/wiki/Column-oriented_DBMS). You're charged according to the total data processed in the columns you select, and the total data per column is calculated based on the types of data in the column. For more information about how your data size is calculated, see [Estimate query costs](https://cloud.google.com/bigquery/docs/best-practices-costs#estimate-query-costs).
- You are charged for queries run against shared data. The data owner is not charged when their data is accessed.
- You aren't charged for queries that return an error or for queries that retrieve [results from the cache](https://cloud.google.com/bigquery/docs/cached-results). For [procedural language jobs](https://cloud.google.com/bigquery/docs/reference/standard-sql/procedural-language) this consideration is provided at a per-statement level.
- Charges are rounded up to the nearest MB, with a minimum 10 MB data processed per table referenced by the query, and with a minimum 10 MB data processed per query.
- Canceling a running query job might incur charges up to the full cost for the query if you let the query run to completion.
- When you run a query, you're charged according to the data processed in the columns you select, even if you set an explicit LIMIT on the results.
- [Partitioning](https://cloud.google.com/bigquery/docs/partitioned-tables) and [clustering](https://cloud.google.com/bigquery/docs/clustered-tables) your tables can help reduce the amount of data processed by queries. As a best practice, use partitioning and clustering whenever possible.
- On-demand (per TiB) pricing is referred to as analysis pricing on the [Google Cloud SKUs](https://cloud.google.com/skus/?filter=bigquery) page.
- When you run a query against a clustered table, and the query includes a filter on the clustered columns, BigQuery uses the filter expression to prune the blocks scanned by the query. This can reduce the number of scanned bytes.

BigQuery provides cost control mechanisms that enable you to cap your query costs. You can set:

- User-level and project-level [custom cost controls](https://cloud.google.com/bigquery/docs/custom-quotas)
- The [maximum bytes billed](https://cloud.google.com/bigquery/docs/best-practices-costs#limit_query_costs_by_restricting_the_number_of_bytes_billed) by a query

For detailed examples of how to calculate the number of bytes processed, see [Query size calculation](https://cloud.google.com/bigquery/docs/estimate-costs#query_size_calculation).

## Capacity compute pricing

BigQuery offers a capacity-based compute pricing model for customers who need additional capacity or prefer a predictable cost for query workloads rather than the on-demand price (per TiB of data processed). The capacity compute model offers pay-as-you-go pricing (with autoscaling) and optional one year and three year commitments that provide discounted prices. You pay for query processing capacity, measured in [slots (virtual CPUs)](https://cloud.google.com/bigquery/docs/slots) over time.

To enable capacity pricing, use [BigQuery reservations](https://cloud.google.com/bigquery/docs/reservations-intro).

BigQuery slot capacity:

- is available in 3 editions: Standard, Enterprise, and Enterprise Plus.
- applies to query costs, including BigQuery ML, DML, and DDL statements.
- does not apply to [storage costs](/bigquery/pricing#storage-pricing) or BI Engine costs.
- does not apply to streaming inserts and using the [BigQuery Storage API](https://cloud.google.com/bigquery/docs/reference/storage).
- can leverage the BigQuery autoscaler.
- is billed per second with a one-minute minimum duration by default. You can opt in to BigQuery fluid scaling at the reservation level for per-second billing with no minimum duration.

Optional BigQuery [slot commitments](https://cloud.google.com/bigquery/docs/reservations-intro#commitments):

- are available for one or three year periods.
- are available in Enterprise and Enterprise Plus editions.
- are regional capacity. Commitments in one region (either customer selected single region or BigQuery selected single region on the customer’s behalf when the customer chooses multi-region) cannot be used in another region.
- can be shared across your entire organization. There is no need to buy slot [commitments](https://cloud.google.com/bigquery/docs/reservations-intro#commitments) for every project.
- are offered with a 50-slot minimum and increments of 50 slots.
- are automatically renewed unless set to cancel at the end of the period.

### Standard Edition

The following table shows the cost of slots in Standard edition.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Default\* (USD)  Consumption model ID: 7754-699E-0EBF | BigQuery CUD - 1 Year\* (USD) Consumption model ID: DD83-D9A3-79AF | BigQuery CUD - 3 Year\* (USD) Consumption model ID: 4D8D-49A7-C5B1 | Details |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| $0.04 / 1 hour | $0.036 / 1 hour | $0.032 / 1 hour | No commitment. Billed per second with a 1-minute minimum. Opt-in to Fluid scaling for no-minimum, per-second billing |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

\*Prices reflect Pay as you go

### Enterprise Edition

The following table shows the cost of slots in Enterprise edition.

Iowa (us-central1)

- Seoul (AWS) (aws-ap-northeast-2)
- Sydney (AWS) (aws-ap-southeast-2)
- Frankfurt (AWS) (aws-eu-central-1)
- Ireland (AWS) (aws-eu-west-1)
- Northern Virginia (AWS) (aws-us-east-1)
- Oregon (AWS) (aws-us-west-2)
- Virginia (Azure) (azure-us-east2)
- Washington (Azure) (azure-westus2)
- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Default\* (USD)  Consumption model ID: 7754-699E-0EBF | BigQuery CUD - 1 Year\* (USD) Consumption model ID: DD83-D9A3-79AF | BigQuery CUD - 3 Year\* (USD) Consumption model ID: 4D8D-49A7-C5B1 | Resource CUDs - 1 Year (USD) | Resource CUDs - 3 Year (USD) |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| $0.06 / 1 hour | $0.054 / 1 hour | $0.048 / 1 hour | $0.048 / 1 hour | $0.036 / 1 hour |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

\*Prices reflect Pay as you go

1Billed per second with a 1 minute minimum

### Enterprise Plus Edition

The following table shows the cost of slots in Enterprise plus edition.

Iowa (us-central1)

- Seoul (AWS) (aws-ap-northeast-2)
- Sydney (AWS) (aws-ap-southeast-2)
- Frankfurt (AWS) (aws-eu-central-1)
- Ireland (AWS) (aws-eu-west-1)
- Northern Virginia (AWS) (aws-us-east-1)
- Oregon (AWS) (aws-us-west-2)
- Virginia (Azure) (azure-us-east2)
- Washington (Azure) (azure-westus2)
- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Default\* (USD)  Consumption model ID: 7754-699E-0EBF | BigQuery CUD - 1 Year\* (USD) Consumption model ID: DD83-D9A3-79AF | BigQuery CUD - 3 Year\* (USD) Consumption model ID: 4D8D-49A7-C5B1 | Resource CUDs - 1 Year (USD) | Resource CUDs - 3 Year (USD) |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| $0.10 / 1 hour | $0.09 / 1 hour | $0.08 / 1 hour | $0.08 / 1 hour | $0.06 / 1 hour |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

\*Prices reflect Pay as you go

1Billed per second with a 1 minute minimum

## BigQuery services pricing

Additional services that are used as part of BigQuery will be billed using the BigQuery services SKU. These services include data transfer service.

The following table shows the various services that are billed using [BigQuery services SKU](https://cloud.google.com/skus?filter=BigQuery%20services).

| Service | How to Use | Notes |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Earth Engine in BigQuery | ST\_RegionStats() calls in BigQuery scripts | This function sends tasks to Earth Engine; Earth Engine Compute Units are translated to BigQuery services slot hours. |
| Python UDF | Refer to [this link](https://cloud.google.com/bigquery/docs/user-defined-functions-python) | BigQuery customers are charged for building and executing Python UDFs. Build charges are proportional to the build-time and the execution charges are proportional to compute and memory usage of the UDF. |

To see pricing, select a region from the drop-down list above the following table:

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Metric | Price (USD) \* Consumption model ID: 7754-699E-0EBF | BigQuery CUD - 1 Year\* (USD) Consumption model ID: DD83-D9A3-79AF | BigQuery CUD - 3 Year\* (USD) Consumption model ID: 4D8D-49A7-C5B1 |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| Compute (per slot-hour) | $0.06 / 1 hour | $0.054 / 1 hour | $0.048 / 1 hour |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

## Storage pricing

Storage pricing is the cost to store data that you load into BigQuery. You pay for *active storage* and *long-term* storage.

- **Active storage** includes any table or table partition that has been modified in the last 90 days.
- **Long-term storage** includes any table or table partition that has not been modified for 90 consecutive days. The price of storage for that table automatically drops by approximately 50%. There is no difference in performance, durability, or availability between active and long-term storage.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Operation | Price (USD) | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Active logical storage | $0.000031507 / 1 gibibyte hour, per 1 month / account | The first 10 GiB is free each month. |
| Long-term logical storage | $0.000021918 / 1 gibibyte hour, per 1 month / account | The first 10 GiB is free each month. |
| Active physical storage | $0.000054795 / 1 gibibyte hour, per 1 month / account | The first 10 GiB is free each month. |
| Long-term physical storage | $0.000027397 / 1 gibibyte hour, per 1 month / account | The first 10 GiB is free each month. |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

See the [physical storage documentation](https://cloud.google.com/bigquery/docs/datasets-intro#dataset_storage_billing_models) for eligibility criteria.

### Pricing details﻿

Storage pricing is based on the amount of data stored in your [tables](https://cloud.google.com/bigquery/docs/tables-intro#table_pricing). [Temporary session tables](https://cloud.google.com/bigquery/docs/sessions-intro) and [temporary multi-statement tables](https://cloud.google.com/bigquery/docs/multi-statement-queries#storage-pricing) are charged for active storage only. There are no storage charges for [temporary cached query result tables](https://cloud.google.com/bigquery/docs/cached-results). There are no charges for time travel and failsafe storage for logical storage. Time travel and failsafe storage charges apply for [physical storage](https://cloud.google.com/bigquery/docs/time-travel#billing).

The size of the data is calculated based on the data types of the individual columns. For a detailed explanation of how data size is calculated, see [Data size calculation](#data-size-calculation).

Storage pricing is prorated per MiB, per second. For example, if you are using active logical storage in us-central1:

- For 512 MiB for half a month, you pay $0.00575 USD
- For 100 GiB for half a month, you pay $1.15 USD
- For 1 TiB for a full month, you pay $23.552 USD

Storage usage is calculated in [gibibytes months (GiB months)](https://en.wikipedia.org/wiki/Gibibyte), where 1 GiB is 230 bytes (1,024 MiB). Similarly, 1 tebibyte (TiB) is 240 bytes (1,024 GiB). The final usage value is the product of data size in gibibytes and storage use time in months.

If the data in a table is not modified or deleted within 90 consecutive days, it is billed at the **long-term storage** rate. There is no degradation of performance, durability, availability, or any other functionality when a table is considered long-term storage.

Each partition of a partitioned table is considered separately for long-term storage pricing. If a partition hasn't been modified in the last 90 days, the data in that partition is considered long term storage and is charged at the discounted price.

If the table is edited, the price reverts back to the regular storage pricing, and the 90-day timer starts counting from zero. Anything that modifies the data in a table resets the timer, including:

| Action | Details |
| --- | --- |
|  |  |
| --- | --- |
| Loading data into a table | Any load or query job that appends data to a destination table or overwrites a destination table. |
| Copying data into a table | Any copy job appends data to a destination table or overwrites a destination table. |
| Writing query results to a table | Any query job that appends data to a destination table or overwrites a destination table. |
| Using data manipulation language (DML) | Using a [DML statement](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-manipulation-language) to modify table data. |
| Using data definition language (DDL) | Using a [CREATE OR REPLACE TABLE](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-definition-language#create_table_statement) statement to replace a table. |
| Streaming data into the table | Ingesting data using the [Storage Write API (REST)](https://docs.cloud.google.com/bigquery/docs/streaming-data-into-bigquery) call. |

All other actions do not reset the timer, including the following:

- Querying a table
- Creating a view that queries a table
- Exporting data from a table
- Copying a table (to another destination table)
- Patching or updating a [table resource](https://cloud.google.com/bigquery/docs/reference/rest/v2/tables)

For tables that reach the 90-day threshold during a billing cycle, the price is prorated accordingly.

Long-term storage pricing applies only to BigQuery storage, not to data stored in [external data sources](https://docs.cloud.google.com/bigquery/external-data-sources) such as Bigtable, Cloud Storage, and Google Drive.

### Data size calculation

When you load data into BigQuery or query the data, you're charged according to the data size. Data size is calculated based on the size of each column's [data type](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types).

The size of your stored data and the size of the data processed by your queries is calculated in [gibibytes (GiB)](https://en.wikipedia.org/wiki/Gibibyte), where 1 GiB is 230 bytes (1,024 MiB). Similarly, 1 tebibyte (TiB) is 240 bytes (1,024 GiB).

For more information, see [Data type sizes](https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types#data_type_sizes).

## Data Transfer Service pricing

You are charged for the compute resources consumed by your data transfers, which is measured in slot-hours.

The total cost for a transfer consists of two components:

1. [Transfer Orchestration](/bigquery/pricing#transfer-orchestration): The resources used to manage the connector execution.
2. [Data Loading & Processing](/bigquery/pricing#data-loading-processing): The resources used to load and merge data into the destination table.

### Transfer Orchestration﻿

You are charged as follows:

| Type | Billing Model | Connectors |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| **Free connectors**   - Alphabet sources (excl. Google Play) - Object storage sources - Migration connectors | No charge. | [**Campaign Manager**](https://cloud.google.com/bigquery/docs/doubleclick-campaign-transfer)**,** [**Cloud Storage**](https://cloud.google.com/bigquery/docs/cloud-storage-transfer)**,** [**Amazon S3**](https://cloud.google.com/bigquery/docs/s3-transfer)**1****,** [**Google Ads**](https://cloud.google.com/bigquery/docs/adwords-transfer)**,** [**Google Ad Manager**](https://cloud.google.com/bigquery/docs/doubleclick-publisher-transfer)**,** [**Google Merchant Center**](https://cloud.google.com/bigquery/docs/merchant-center-transfer)**,** [**Search Ads 360**](https://cloud.google.com/bigquery/docs/sa360-transfer)**,** [**YouTube Channel**](https://cloud.google.com/bigquery/docs/youtube-channel-transfer)**,** [**YouTube Content Owner**](https://cloud.google.com/bigquery/docs/youtube-content-owner-transfer)**,** [**Amazon Redshift**](https://cloud.google.com/bigquery/docs/migration/redshift-overview)**1****,** [**Teradata**](https://cloud.google.com/bigquery/docs/migration/teradata-overview)**12****,** [**Azure Blob Storage**](https://cloud.google.com/bigquery/docs/blob-storage-transfer), [**Display & Video 360**](https://cloud.google.com/bigquery/docs/display-video-transfer), [**Google Analytics 4**](https://cloud.google.com/bigquery/docs/google-analytics-4-transfer), [**Comparison Shopping Service (CSS) Center****PREVIEW**](https://docs.cloud.google.com/bigquery/docs/css-center-transfer-schedule-transfers)**,** [**Google Merchant Center****PREVIEW**](https://cloud.google.com/bigquery/docs/merchant-center-transfer), [**Hive Managed Tables****PREVIEW**](https://cloud.google.com/bigquery/docs/migration/hive-overview) **and** [**Snowflake Migration****PREVIEW**](https://cloud.google.com/bigquery/docs/migration/snowflake-transfer)**.** |
| **﻿Paid connectors**   - All other sources | Consumption-based, measured in slot-hours. [See details.](/bigquery/pricing#consumption-based-pricing)    Note: Connectors in “Preview” will not be charged. Billing will start once connector are GA. | **GA Connectors:**  [**Salesforce**](https://cloud.google.com/bigquery/docs/salesforce-transfer)**,** [**ServiceNow**](https://cloud.google.com/bigquery/docs/servicenow-transfer)**,** [**Salesforce Marketing Cloud (SFMC)**](https://cloud.google.com/bigquery/docs/sfmc-transfer), [**Facebook Ads**](https://cloud.google.com/bigquery/docs/facebook-ads-transfer), [**MySQL**](https://cloud.google.com/bigquery/docs/mysql-transfer), [**PostgreSQL**](https://cloud.google.com/bigquery/docs/postgresql-transfer) **and** [**Oracle**](https://cloud.google.com/bigquery/docs/oracle-transfer)**.**    **Preview Connectors:**  [**Stripe**](https://docs.cloud.google.com/bigquery/docs/stripe-transfer) **,** [**Paypal**](https://docs.cloud.google.com/bigquery/docs/paypal-transfer),[**HubSpot**]( https://cloud.google.com/bigquery/docs/hubspot-transfer)**,** [**Klaviyo**](https://cloud.google.com/bigquery/docs/klaviyo-transfer) **and** [**SQL Server**](https://cloud.google.com/bigquery/docs/sqlserver-transfer)**.** |
| $25 per unique [Package Name](/bigquery/pricing#google-play-package-name) in the Installs\_country table. [See details.](/bigquery/pricing#google-play-package-name) | [**Google Play**](https://cloud.google.com/bigquery/docs/play-transfer) |
| **Connectors offered by partners** | Costs apply. [See details.](/bigquery/pricing#third-party-connectors) | For more information refer to individual connectors in the [Marketplace](https://cloud.google.com/marketplace). |

### **Notes on transfer pricing**

1. Costs can be incurred outside of Google Cloud by using the BigQuery Data Transfer Service, such as AWS or Azure data transfer charges.

2. Data is *not* automatically deleted from your Cloud Storage bucket after it is uploaded to BigQuery. Consider deleting the data from your Cloud Storage bucket to avoid additional storage costs. See [Cloud Storage pricing](https://cloud.google.com/storage/pricing)

### Consumption-based pricing

You are charged for the compute resources consumed by your data transfers, which is measured in slot-hours.

The following table shows the cost of slots.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Default\* (USD)  Consumption model ID: 7754-699E-0EBF | BigQuery CUD - 1 Year\* (USD) Consumption model ID: DD83-D9A3-79AF | BigQuery CUD - 3 Year\* (USD) Consumption model ID: 4D8D-49A7-C5B1 |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| $0.06 / 1 hour | $0.054 / 1 hour | $0.048 / 1 hour |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

### Cost Estimation

To estimate costs, you can use a conservative guideline of up to 20 slot-hours for each hour of a transfer’s run time. In the us-central1 region, this is equivalent to an estimated upper bound of $1.20 per hour of transfer run time. This is for planning purposes, and actual slot-hour consumption may differ.

### Google Play Package Name

Every Android app has a unique application ID that looks like a Java package name, such as com.example.myapp. The [Installs](https://support.google.com/googleplay/android-developer/answer/6135870#statistics&zippy=%2Cinstalls) report contains a column of "Package Name". The number of unique package names is used for calculating usage of transfers.

Each transfer you create generates one or more runs per day. Package names are only counted on the day a transfer run completes. For example, if a transfer run begins on July 14th but completes on July 15th, the package names are counted on July 15th.

If a unique package name is encountered in more than one transfer run on a particular day, it is counted only once. Package names are counted separately for different transfer configurations. If a unique package name is encountered in runs for two separate transfer configurations, the package name is counted twice.

If a package name appeared every day for an entire month, you would be charged the full $25 for that month. Otherwise, if it appeared for a part of the month, the charge would be prorated.

Example#1: If we sync for 1 application - com.smule.singandroid, will it cost us $25 per month + storage price for BigQuery?

The answer is $25 per month (prorated) + storage/querying costs from BigQuery.

Example#2: If we sync all historic data (for 10 years), will we be charged for 120 months or for 1 month, because we transferred them at once?

The answer is still $25 per month (prorated) + storage/querying costs from BigQuery, since we charge $25 per unique [Package Name](https://cloud.google.com/bigquery/pricing#google-play-package-name) in the Installs\_country table, regardless of how many years the historic data goes back to that unique Package Name.

### Third-party Connectors

Costs apply for connectors provided by third-party partners. The pricing model differs for different partners and connectors. For more pricing details, refer to individual connectors when enrolling in [Marketplace](https://cloud.google.com/marketplace).

### Data Loading & Processing

You are charged as follows:

| Destination Type | Operation Type | Data Loading & Processing Billing Model | Details |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| BigQuery Native Tables | Load | Free | Standard load jobs into BigQuery native tables. |
| Merge | Standard BigQuery Rates | Standard merge jobs into BigQuery native tables. |
| Lakehouse for Apache Iceberg tables | Load & Merge | Standard Lakehouse for Apache Iceberg Rates | Standard load and merge jobs into Lakehouse for Apache Iceberg tables. |

### How to Track Costs

To view the total cost of your transfers—aggregating both Transfer Orchestration and Data Loading & Processing—filter your billing reports by the following label:

Key: goog-bq-feature-type

Value: DATA\_TRANSFER\_SERVICE

**Note**: Starting August 11, 2026, all Data Transfer Service SKUs will be unified under the label value: data\_transfer\_service

## BigQuery Omni pricing

BigQuery Omni offers the following pricing models depending on your workloads and needs.

### On-Demand compute pricing

Similar to BigQuery on-demand analysis model, BigQuery Omni queries, by default are billed using the on-demand (per TiB) pricing model, where you pay for the data scanned by your queries.

With on-demand pricing, you will generally have access to a large pool of concurrent slots, shared among all queries in a single project. Periodically, BigQuery Omni will temporarily burst beyond this limit to accelerate smaller queries. In addition, you might have fewer slots available if there is a high amount of contention for capacity in a specific location.

BigQuery Omni on-demand (per TiB) query pricing is as follows:

Seoul (AWS) (aws-ap-northeast-2)

- Seoul (AWS) (aws-ap-northeast-2)
- Sydney (AWS) (aws-ap-southeast-2)
- Frankfurt (AWS) (aws-eu-central-1)
- Ireland (AWS) (aws-eu-west-1)
- Northern Virginia (AWS) (aws-us-east-1)
- Oregon (AWS) (aws-us-west-2)
- Virginia (Azure) (azure-us-east2)
- Washington (Azure) (azure-westus2)

| Item | Price (USD) |
| --- | --- |
|  |  |
| --- | --- |
| BigQuery Omni on-demand | $9.125 / 1 tebibyte |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Pricing details

The details and limitations are similar to BigQuery analysis pricing. Note the following regarding on-demand (per TiB) query charges:

- BigQuery uses a [columnar data structure.](https://en.wikipedia.org/wiki/Column-oriented_DBMS) You're charged according to the total data processed in the columns you select, and the total data per column is calculated based on the types of data in the column. For more information about how your data size is calculated, see [Data size calculation.](/bigquery/pricing#data-size-calculation)
- You aren't charged for queries that return an error or for queries that retrieve [results from the cache.](https://cloud.google.com/bigquery/docs/cached-results) For [procedural language jobs](https://cloud.google.com/bigquery/docs/reference/standard-sql/procedural-language) this consideration is provided at a per-statement level.
- Charges are rounded up to the nearest MB, with a minimum 10 MB data processed per table referenced by the query, and with a minimum 10 MB data processed per query.
- Canceling a running query job might incur charges up to the full cost for the query if you let the query run to completion.
- When you run a query, you're charged according to the data processed in the columns you select, even if you set an explicit LIMIT on the results.
- [Partitioning](https://cloud.google.com/bigquery/docs/partitioned-tables) and [clustering](https://cloud.google.com/bigquery/docs/clustered-tables) your tables can help reduce the amount of data processed by queries. As a best practice, use partitioning and clustering whenever possible.
- On-demand (per TiB) pricing is referred to as analysis pricing on the [Google Cloud SKUs](https://cloud.google.com/skus/?filter=bigquery) page.
- When you run a query against a clustered table, and the query includes a filter on the clustered columns, BigQuery uses the filter expression to prune the blocks scanned by the query. This can reduce the number of scanned bytes.

BigQuery provides cost control mechanisms that enable you to cap your query costs. You can set:

- User-level and project-level [custom cost controls.](https://cloud.google.com/bigquery/docs/custom-quotas)
- The [maximum bytes billed](https://cloud.google.com/bigquery/docs/best-practices-costs#limit_query_costs_by_restricting_the_number_of_bytes_billed) by a query

### BigQuery Omni with editions

BigQuery Omni regions support [BigQuery editions](/bigquery/pricing#editions-commitment-bundle). At present only Enterprise Edition is supported in Omni regions

The following table shows the cost of slots in Omni regions

Seoul (AWS) (aws-ap-northeast-2)

- Seoul (AWS) (aws-ap-northeast-2)
- Sydney (AWS) (aws-ap-southeast-2)
- Frankfurt (AWS) (aws-eu-central-1)
- Ireland (AWS) (aws-eu-west-1)
- Northern Virginia (AWS) (aws-us-east-1)
- Oregon (AWS) (aws-us-west-2)
- Virginia (Azure) (azure-us-east2)
- Washington (Azure) (azure-westus2)

Show discount options

| Number of slots | PAYG (No commitment) (USD) | Resource CUDs - 1 Year (USD) | Resource CUDs - 3 Year (USD) |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| 100 | $7.50 / 1 hour | $6.00 / 1 hour | $4.50 / 1 hour |

### Omni Cross Cloud Data Transfer

When using Omni’s Cross Cloud capabilities (Cross Cloud Transfer, Create Table as Select, Insert Into Select, Cross Cloud Joins, and Cross Cloud Materialized Views) that involve data moving from AWS or Azure to Google Cloud, there will be additional charges for data transfer.

Specifically for Cross-Cloud Materialized Views, Create Table as Select, Insert Into Select, and Cross Cloud Joins there are no charges during Preview. Starting 29 February 2024, these services will be generally available and you will be charged for data transfer. You will be charged for data transfer only when using any of the above listed services from an AWS or Azure region to a Google Cloud BigQuery region. You will be charged on a per GiB rate based on the amount of data transferred from AWS or Azure to Google Cloud.

| SKU | Billing model | Price (USD) |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Cross-cloud data transfer from AWS North Virginia (aws-us-east-1) to Google Cloud North America | usage-based | $0.09 / 1 gibibyte |
| Cross-cloud data transfer from Azure North Virginia (azure-eastus2) to Google Cloud North America | usage-based | $0.0875 / 1 gibibyte |
| Cross-cloud data transfer from AWS Seoul (aws-ap-northeast-2) to Google Cloud Asia | usage-based | $0.126 / 1 gibibyte |
| Cross-cloud data transfer from AWS Oregon (aws-us-west-2) to Google Cloud North America | usage-based | $0.09 / 1 gibibyte |
| Cross-cloud data transfer from AWS Ireland (aws-eu-west-1) to Google Cloud Europe | usage-based | $0.09 / 1 gibibyte |
| Cross-cloud data transfer from AWS Sydney (aws-ap-southeast-2) to Google Cloud Oceania | usage-based | $0.114 / 1 gibibyte |
| Cross-cloud data transfer from AWS Frankfurt (aws-eu-central-1) to Google Cloud Europe | usage-based | $0.09 / 1 gibibyte |

### Omni Managed Storage

When using Omni’s Cross Cloud Materialized Views capability, you will also be charged for creation of local materialized views which is on BigQuery Managed Storage on AWS. You will be charged a per GiB for the amount of physical storage that is used for the local materialized view.

Seoul (AWS) (aws-ap-northeast-2)

- Seoul (AWS) (aws-ap-northeast-2)
- Sydney (AWS) (aws-ap-southeast-2)
- Frankfurt (AWS) (aws-eu-central-1)
- Ireland (AWS) (aws-eu-west-1)
- Northern Virginia (AWS) (aws-us-east-1)
- Oregon (AWS) (aws-us-west-2)

| Operation | Price (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Active physical storage | $0.000071233 / 1 gibibyte hour |
| Long-term physical storage | $0.000035616 / 1 gibibyte hour |

## Data ingestion pricing

BigQuery offers two modes of data ingestion:

- **Batch loading**. [Load source files](https://cloud.google.com/bigquery/docs/batch-loading-data) into one or more BigQuery tables in a single batch operation.
- **Streaming**. Stream data one record at a time or in small batches using the [BigQuery Storage Write API](https://cloud.google.com/bigquery/docs/write-api) (gRPC) or [Storage Write API (REST)](https://docs.cloud.google.com/bigquery/docs/write-api-rest).

For more information about which mode to choose, see [Introduction to loading data](https://cloud.google.com/bigquery/docs/loading-data).

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Operation | Pricing | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Batch Loading | Free using the shared slot pool named default-pipeline. | Customers can choose [editions pricing](/bigquery/pricing#capacity-compute-pricing)for guaranteed capacity. Once the data is loaded into BigQuery, you are charged for storage. |
| Streaming inserts (Storage Write API (REST)) | $0.01 / 200 mebibyte | You are charged for rows that are successfully inserted. Individual rows are calculated using a 1 KB minimum size. |
| BigQuery Storage Write API (gRPC) | $0.025 / 1 gibibyte, per 1 month / account | The first 2 TiB per month are free. |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Pricing details

By default, you are not charged for batch loading data from Cloud Storage or from local files into BigQuery. Cross-region load jobs are billed for network usage under [Network Data Transfer SKUs](https://cloud.google.com/skus?filter=Network%20Data%20Transfer%20GCP%20Inter%20Region%20storage&currency=USD).

Load jobs by default use a shared pool of slots. BigQuery does not make guarantees about the available capacity of this shared pool or the throughput you will see. Alternatively, you can purchase dedicated slots to run load jobs. You are charged [capacity-based pricing](/bigquery/pricing#capacity-compute-pricing) for dedicated slots. When load jobs are assigned to a reservation, they lose access to the free pool. For more information, see [Assignments](https://cloud.google.com/bigquery/docs/reservations-intro#assignments).

Once your data is loaded into BigQuery, it is subject to BigQuery [storage pricing](/bigquery/pricing#storage-pricing). If you load data from Cloud Storage, you are charged for storing the data in Cloud Storage. For details, see [Data storage](https://cloud.google.com/storage/pricing#storage-pricing) on the Cloud Storage pricing page.

## Data extraction pricing

BigQuery offers the following modes of data extraction:

- **Batch export**. Use an an [extract job](https://cloud.google.com/bigquery/docs/managing-jobs) to export table data to [Cloud Storage](https://cloud.google.com/bigquery/docs/exporting-data). There is no processing charge for exporting data from a BigQuery table using an extract job. Cross-region extract jobs are billed under [General Data Transfer Networking Traffic for Google Cloud Cross Region SKUs](https://cloud.google.com/skus?currency=USD&filter=General%20Data%20Transfer%20Networking%20Traffic%20for%20Google%20Cloud%20Cross%20Region).
- **Export query results**. Use the [EXPORT DATA](https://cloud.google.com/bigquery/docs/reference/standard-sql/export-statements) statement to export query results to [Cloud Storage](https://cloud.google.com/bigquery/docs/exporting-data), [Bigtable](https://cloud.google.com/bigquery/docs/export-to-bigtable), or [Spanner](https://cloud.google.com/bigquery/docs/export-to-spanner). You are billed for the compute cost to process the query statement.
- **Streaming reads**. Use the [Storage Read API](https://cloud.google.com/bigquery/docs/reference/storage) to perform high-throughput reads of table data. You are billed for the amount of data read.

**Note:** You are not charged for data extraction or data transfer when accessing [query results](https://cloud.google.com/bigquery/docs/writing-results) in the Google Cloud console, BigQuery API, or any other clients, such as Looker.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Operation | Pricing | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Batch exports | Free using the shared slot pool. | You can export up to [50 tebibytes per day](https://cloud.google.com/bigquery/quotas#export_jobs)for free using the shared slot pool. You are charged for the data stored in Cloud Storage. |
| Streaming reads (BigQuery Storage Read API) | $1.10 / 1 tebibyte, per 1 month / account | Customers can read up to 300 TiB of data per month at no charge. |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Batch export data transfer pricing

You are charged for data transfer when you export data in batch from BigQuery to a Cloud Storage bucket or Spanner table in another region, as follows:

| Case | Example | Rate |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Export within the same location | From us-east1 to us-east1 | Free |
| Export from BigQuery US multi-region | From US multi-region to us-central1 (Iowa) | Free |
| Export from BigQuery US multi-region | From US multi-region to any region (except us-central1 (Iowa)) | See following table |
| Export from BigQuery EU multi-region | From EU multi-region to europe-west4 (Netherlands) | Free |
| Export from BigQuery EU multi-region | From EU multi-region to any region (except europe-west4 (Netherlands)) | See following table |
| Export across locations | From us-east1 to us-central1 | See following table |

**Note:** All prices are in $/GiB and all GiB are in physical bytes.

|  | North America | Europe | Asia | Indonesia | Oceania | Middle East | Latin America | Africa |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **North America** | $0.02 | $0.05 | $0.08 | $0.10 | $0.10 | $0.11 | $0.14 | $0.11 |
| **Europe** | $0.05 | $0.02 | $0.08 | $0.10 | $0.10 | $0.11 | $0.14 | $0.11 |
| **Asia** | $0.08 | $0.08 | $0.08 | $0.10 | $0.10 | $0.11 | $0.14 | $0.11 |
| **Indonesia** | $0.10 | $0.10 | $0.10 | $0.08 | $0.08 | $0.11 | $0.14 | $0.14 |
| **Oceania** | $0.10 | $0.10 | $0.10 | $0.08 | $0.08 | $0.11 | $0.14 | $0.14 |
| **Middle East** | $0.11 | $0.11 | $0.11 | $0.11 | $0.11 | $0.08 | $0.14 | $0.11 |
| **Latin America** | $0.14 | $0.14 | $0.14 | $0.14 | $0.14 | $0.14 | $0.20 | $0.14 |
| **Africa** | $0.11 | $0.11 | $0.11 | $0.14 | $0.14 | $0.11 | $0.14 | $0.11 |

### Storage Read API data transfer within Google Cloud

| Case | Examples | Rate |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Accessing cached query results from [temporary tables](https://cloud.google.com/bigquery/docs/cached-results#how_cached_results_are_stored) | - Temporary tables "anonymous dataset" | Free |
| Data reads within the same location | - From us-east1 to us-east1 | Free |
| Data read from a [BigQuery multi-region](https://cloud.google.com/bigquery/docs/locations#multi-regional-locations) to a different BigQuery location, and both locations are on the same continent. | - From us to us-east1 - From eu to europe-west1 | Free |
| Data read between different locations on the same continent (assuming none of the above free cases apply) | - From us-east1 to northamerica-northeast1 - From europe-west1 to europe-north1 | $0.01 / 1 gibibyte |
| Data moves between different continents within Google cloud and neither is Australia. | - From us to asia - From europe-west1 to southamerica-east1 | $0.08 / 1 gibibyte |
| Data moves between different continents within Google cloud and one is Australia. | - From us to australia-southeast1 - From australia-southeast1 to europe-west1 | $0.15 / 1 gibibyte |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Storage Read API general network usage

|  | Price (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Data Transfer to Worldwide Destinations (excluding Asia & Australia) | 0 tebibyte to 1 tebibyte  $0.12 / 1 gibibyte, per 1 month / account  1 tebibyte to 10 tebibyte  $0.11 / 1 gibibyte, per 1 month / account  10 tebibyte and above  $0.08 / 1 gibibyte, per 1 month / account |
| Data Transfer to Asia Destinations (excluding China, but including Hong Kong) | 0 tebibyte to 1 tebibyte  $0.12 / 1 gibibyte, per 1 month / account  1 tebibyte to 10 tebibyte  $0.11 / 1 gibibyte, per 1 month / account  10 tebibyte and above  $0.08 / 1 gibibyte, per 1 month / account |
| Data Transfer to China Destinations (excluding Hong Kong) | 0 tebibyte to 1 tebibyte  $0.19 / 1 gibibyte, per 1 month / account  1 tebibyte to 10 tebibyte  $0.18 / 1 gibibyte, per 1 month / account  10 tebibyte and above  $0.15 / 1 gibibyte, per 1 month / account |
| Data Transfer to Australia Destinations | 0 tebibyte to 1 tebibyte  $0.19 / 1 gibibyte, per 1 month / account  1 tebibyte to 10 tebibyte  $0.18 / 1 gibibyte, per 1 month / account  10 tebibyte and above  $0.15 / 1 gibibyte, per 1 month / account |
| Data transfer in | Free |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Storage Read API pricing details

The Storage Read API has an on-demand price model. With on-demand pricing, BigQuery charges for the number of bytes processed (also referred to as bytes read). On-demand pricing is solely based on usage, with a bytes read free tier of 300 TiB per month for each billing account. Bytes scanned as part of reads from [temporary tables](https://cloud.google.com/bigquery/docs/cached-results#how_cached_results_are_stored) are free and do not count against the 300TiB free tier. This free bytes read 300 TiB is on the bytes-read component, and does not apply to associated outbound data transfer.

Note the following regarding Storage Read API charges:

- You are charged according to the total amount of data read. The total data read per column is calculated based on the type of data in the column, and the size of the data is calculated based on the column's data type. For a detailed explanation of how data size is calculated, see [Data size calculation](/bigquery/pricing#data-size-calculation).
- You are charged for any data read in a read session even if a **ReadRows** call fails.
- If you cancel a ReadRows call before the end of the stream is reached, you are charged for any data read before the cancellation. Your charges can include data that was read but not returned to you before the cancellation of the **ReadRows** call.
- As a best practice, use partitioned and clustered tables whenever possible. You can reduce the amount of data read by using a **WHERE** clause to prune partitions. For more information, see [Querying partitioned tables](https://cloud.google.com/bigquery/docs/querying-partitioned-tables#querying_partitioned_tables_2).
- When using Interconnect, Cloud [Interconnect pricing](https://cloud.google.com/network-connectivity/docs/interconnect/pricing#egress-traffic-from-a-vpc-network-through-an-interconnect-connection_1) applies instead of BigQuery Storage Read API General Network Usage prices.

## Data replication pricing

Besides copy operations within the same region, BigQuery offers two modes of replicating (copying) data between regions. You can perform a one-time copy operation, or use incremental, ongoing replication. Your options for copying data across regions include the following:

- **Cross-region copy**. One time or scheduled copy of table data to between regions or multi-regions, see [copy datasets](https://cloud.google.com/bigquery/docs/managing-datasets#copy-datasets) or [copy tables](https://cloud.google.com/bigquery/docs/managing-tables#copy_tables_across_regions). Cross-region copy is billed under [General Data Transfer Networking Traffic for Google Cloud Cross Region SKUs](https://cloud.google.com/skus?currency=USD&filter=General%20Data%20Transfer%20Networking%20Traffic%20for%20Google%20Cloud%20Cross%20Region).
- **Cross-region replication**. Ongoing, incremental replication of a dataset between two or more different regions or multi-regions, see [cross-region dataset replication](https://cloud.google.com/bigquery/docs/data-replication).
- **Cross-region Turbo replication**. High performance, ongoing, incremental replication of a dataset between two or more different regions or multi-regions. Available only with [managed disaster recovery](https://cloud.google.com/bigquery/docs/managed-disaster-recovery).

Both cross-region replication and cross-region Turbo replication are billed under the [BigQuery Network Egress Replication SKUs](https://cloud.google.com/skus/sku-groups/bigquery-network-egress-replication).

### Storage for replicated data

Replicated data stored in the destination region or multi-region is charged according to [BigQuery storage pricing](/bigquery/pricing#storage-pricing).

### Data transfer pricing for replicated data

You are charged for data transfer for the volume of data replicated. The use cases and breakdown of data transfer charges are provided as follows:

| Case | Example | Rate |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Replicate within the same location | From us-east1 to us-east1, From US multi-region to US multi-region, From EU multi-region to EU multi-region | Free |
| Replicate from BigQuery US multi-region to us-central1 or vice-versa | US multi-region to us-central1 (Iowa), us-central1 (Iowa) to US multi-region | Free |
| Replicate from BigQuery US multi-region to any other region not in US multi-region | From US multi-region to any region (except us-central1 (Iowa)) | See following table |
| Replicate from BigQuery EU multi-region or vice-versa | From EU multi-region to europe-west4 (Netherlands), europe-west4 (Netherlands) to EU multi-region | Free |
| Replicate from BigQuery EU multi-region to any other region not in EU multi-region | From EU multi-region to any region (except europe-west4 (Netherlands)) | See following table |
| Replicate across locations | From us-east1 to us-central1 | See following table |

**Note:** All prices are in $/GiB and all GiB are in physical bytes.

|  | North America | Europe | Asia | Indonesia | Oceania | Middle East | Latin America | Africa |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **North America** | $0.02 | $0.05 | $0.08 | $0.10 | $0.10 | $0.11 | $0.14 | $0.11 |
| **Europe** | $0.05 | $0.02 | $0.08 | $0.10 | $0.10 | $0.11 | $0.14 | $0.11 |
| **Asia** | $0.08 | $0.08 | $0.08 | $0.10 | $0.10 | $0.11 | $0.14 | $0.11 |
| **Indonesia** | $0.10 | $0.10 | $0.10 | $0.08 | $0.08 | $0.11 | $0.14 | $0.14 |
| **Oceania﻿** | $0.10 | $0.10 | $0.10 | $0.08 | $0.08 | $0.11 | $0.14 | $0.14 |
| **Middle East** | $0.11 | $0.11 | $0.11 | $0.11 | $0.11 | $0.08 | $0.14 | $0.11 |
| **Latin America** | $0.14 | $0.14 | $0.14 | $0.14 | $0.14 | $0.14 | $0.20 | $0.14 |
| **Africa** | $0.11 | $0.11 | $0.11 | $0.14 | $0.14 | $0.11 | $0.14 | $0.11 |

## Notebook runtime pricing

BigQuery Studio Notebooks rely on a default notebook runtime that uses a [Colab Enterprise runtime](https://cloud.google.com/colab/docs/runtimes) to enable notebook code execution. The default Colab Enterprise runtime consumes compute and disk (both SSD and PD) resources.

Billing for these resources is metered as pay-as-you go slots as outlined below. These slots are billed under the [BigQuery Standard Edition SKU](https://cloud.google.com/skus/sku-groups/bigquery-standard-edition-payg).

Notebooks that use a non-default runtime are billed under Gemini platform SKUs.

The default notebook runtime is a Google-provisioned virtual machine (VM) that can run the code in your notebook (IPYNB file). This allows BigQuery customers to execute python script and is not charged after idle time.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Sydney (australia-southeast1)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Sao Paulo (southamerica-east1)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Resource | Pricing (USD) |
| --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| Default notebook runtime compute | $0.160827408 / 1 hour | $0.14474466 / 1 hour | $0.128661928 / 1 hour |

\*The Pay as you go slots, will be metered in the edition that is being used at the project level.

The default notebook allocates PD and SSD in the background to help users install new data science packages and maintain their work beyond the Python code they execute. Once the PD and SSD is released, you will not see charges.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Sydney (australia-southeast1)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Sao Paulo (southamerica-east1)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Las Vegas (us-west4)

| Resource | Pricing (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Default notebook SSD | $0.000279452 / 1 gibibyte hour |
| Default notebook PD | $0.000065753 / 1 gibibyte hour |

BigQuery Studio notebook pricing details:

- Default runtime configuration may change to improve usability. Details can be found [here](https://cloud.google.com/colab/docs/runtimes#default-runtime).
- Colab Enterprise runtimes shut down after 180 minutes of inactivity by default. [This page](https://cloud.google.com/colab/docs/idle-shutdown) describes the idle shutdown feature and how to change the default idle shutdown settings or turn the feature off when you create a runtime template.

## BigQuery ML pricing

BigQuery ML [models](https://cloud.google.com/bigquery/docs/bigqueryml-intro#overview) can be classified into two different categories: built-in models and external models. BigQuery ML built-in models are trained within BigQuery, such as linear regression, logistic regression, k-means, matrix factorization, PCA, and ARIMA models. The pre trained TimesFM model is also considered a built-in model. BigQuery ML external models are trained utilizing other Google Cloud services, DNN, boosted tree and random forest (which are trained on [Gemini platform](https://cloud.google.com/products/gemini-enterprise-agent-platform)) and AutoML models (which are trained on the [Gemini platform tables backend](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview)). BigQuery ML model training pricing is based on the model type and your usage pattern, as well as your pricing model: editions or on-demand. BigQuery ML prediction and evaluation functions are executed within BigQuery ML for all model types, priced as explained below.

### BigQuery ML editions pricing

BigQuery ML is available in Enterprise and Enterprise Plus Editions for customers who prefer a compute capacity (number of slots) based pricing model over the on-demand (number of bytes processed) model. Customers can use Enterprise or Enterprise Plus reservations to use all features of BigQuery ML. BigQuery ML usage will be included in the BigQuery Editions usage.

Reservations to create built-in models

BigQuery has three job types for reservation assignment: QUERY, PIPELINE, and ML\_EXTERNAL. QUERY assignments, which are used for analytical queries, are also used to run CREATE MODEL queries for BigQuery ML built-in models. Built-in model training and analytical queries share the same pool of resources in their assigned reservations, and have the same behavior regarding being preemptible, and using idle slots from other reservations.

Reservations to create external models

Because external models are trained outside of BigQuery, these workloads are not preemptible. As a result, to ensure other workloads are not impacted, only reservations with ML\_EXTERNAL job type assignment can be used for these external jobs. [Reservations workload management](https://cloud.google.com/bigquery/docs/reservations-workload-management) describes how to create reservations for external model training jobs. The slots usage per job is calculated to maintain the price parity between BigQuery slots and external Google Cloud service costs.

**Note:** You can add a **ML\_EXTERNAL** job type assignment to reservations that you want to use for building BigQuery ML external models. When slots in the reservation are shared by both **QUERY**/**PIPELINE** and **ML\_EXTERNAL** jobs, **QUERY**/**PIPELINE** jobs can use the slots only when they are available. Thus, it is important to ensure all critical **QUERY** and **PIPELINE** jobs run in their own reservations, as **ML\_EXTERNAL** jobs are not preemptible. **ML\_EXTERNAL** jobs cannot use idle slots from other reservations. On the other hand, if slots in this reservation (with **ML\_EXTERNAL** assignment) are available, jobs from other reservations (with ignore\_idle\_slots=false) can use them.

**Note:** To create an AutoML Tables model, you need approximately 1000 **ML\_EXTERNAL** slots. The number of slots is subject to change based on [Gemini platform tables backend](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview) pricing. Meanwhile, the number of external slots used to train other BigQuery ML external models (such as DNN, Boosted Tree, Random Forest etc.) is dynamically determined in order to scale the training job horizontally. More specifically, the Gemini platform training scale tier (Virtual Machine configurations for chief worker, parameter servers and workers) is determined at runtime based on the training data size and model type. The BigQuery ML service then reserves a number of slots equivalent to the total VM price from your **ML\_EXTERNAL** reservations.

### BigQuery ML on-demand pricing﻿

BigQuery ML pricing for on-demand queries depends on the type of operation: model type, model creation, model evaluation, model inspection, or model prediction. For the models that support it, hyperparameter tuning is billed at the same rate as model creation. The cost of the model training associated with hyperparameter tuning is the sum of the cost of all executed trials.

**Note:** Matrix factorization models are only available to editions customers or customers with [reservations](https://cloud.google.com/bigquery/docs/reservations-intro).

BigQuery ML on-demand pricing is as follows:

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Operation | Pricing | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Logistic regression model creation1  Linear regression model creation1  K-means clustering model creation1  PCA model creation  Time series model creation1,2  ﻿Contribution analysis model creation | $312.50 / 1 tebibyte, per 1 month / account | An additional label is added to the billing record to distinguish between BigQuery ML model creation and regular BigQuery costs.  The key is bigquery.googleapis.com/bqml, and the value can be one of the following:   - bqml\_linear\_reg\_training - bqml\_logistic\_reg\_training - bqml\_kmeans\_training - bqml\_pca\_training - bqml\_matrix\_factorization\_training - bqml\_arima\_plus\_training - bqml\_arima\_plus\_xreg\_training - bqml\_contribution\_analysis\_training |
| AutoML Tables model creation1  DNN model creation1  Wide-and-Deep model creation1  Boosted tree model creation  Random forest model creation  Autoencoder model creation1 | $6.25 / 1 tebibyte, per 1 month / account | The total cost of a job is the sum of the following two costs:   - BigQuery data processing cost (for preprocessing) - Passthrough Gemini platform cost (for training)   The cost is converted to BigQuery ML bytes processed, and two billing records with different labels are reported for the job:  For BigQuery cost, the key is bigquery.googleapis.com/bqml and the value is bqml\_analytic. For external Gemini platform service costs, the key is bigquery.googleapis.com/bqml, and the value can be one of the following: 1) CAIP; 2) AUTOML\_TABLES. |
| Matrix factorization model creation | Not supported | Matrix factorization is only available to editions customers or customers with [reservations](https://cloud.google.com/bigquery/docs/reservations-intro)(Enterprise or Enterprise+). |
| Evaluation, inspection, and prediction (all model types except remote model3) | $6.25 / 1 tebibyte, per 1 month / account | Charges from evaluation, inspection, and prediction queries are included in the 1 TiB of data per month under the BigQuery analysis free tier. |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

1The **CREATE MODEL** statement stops at 50 iterations for iterative models. This applies to both on-demand and editions pricing.

2For time series models, when auto-arima is enabled for automatic hyper-parameter tuning, multiple candidate models are fitted and evaluated during the training phase. In this case, the number of bytes processed by the input **SELECT** statement is multiplied by the number of candidate models, which can be controlled by the [AUTO\_ARIMA\_MAX\_ORDER](https://cloud.google.com/bigquery-ml/docs/reference/standard-sql/bigqueryml-syntax-create-time-series#auto_arima_max_order)training option for **ARIMA\_PLUS** or the [AUTO\_ARIMA\_MAX\_ORDER](https://cloud.google.com/bigquery-ml/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series#auto_arima_max_order)training option for **ARIMA\_PLUS\_XREG**. This applies to both on-demand and editions pricing. The following notes apply to time series model creation:

- For single time series forecasting with auto-arima enabled, when **AUTO\_ARIMA\_MAX\_ORDER** is (1, 2, 3, 4, 5), the number of candidate models is (6, 12, 20, 30, 42) respectively if non-seasonal *d* equals one; otherwise, the number of candidate models is (3, 6, 10, 15, 21).
- For multiple time series forecasting using **TIME\_SERIES\_ID\_COL**, the charge is for (6, 12, 20, 30, 42) candidate models when **AUTO\_ARIMA\_MAX\_ORDER** is (1, 2, 3, 4, 5) respectively.
- Note that this model selection only applies to model creation. For model evaluation, inspection, and prediction, only the selected model is used, with regular query pricing.

3See BigQuery ML Remote Model Inference for details.

### TabFM on BigQuery

TabFM on BigQuery will be moving to a token based pricing from 11/17/2026 onwards, whereby you will be charged for TabFM tokens consumed in your query and for BigQuery slot used/bytes processed for non model inference parts of the query.

TabFM on BigQuery token computation and pricing is as follows:

**Input tokens =** (train rows \* columns + predict rows \* (columns - 1)) \* n\_ensembles

**Output tokens =** prediction rows \* n\_ensembles

Where:

- train\_row is the number of input training rows
- prediction\_row is the number of rows to predict label
- columns is the number of feature columns and target label column referenced
- n\_ensemble is the number of differently shuffled versions of data the model predicts on and averages to get a more accurate prediction

| Item | Price (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Input tokens | $0.05 / mtok |
| Output tokens | $0.20 / mtok |

### TimesFM 3.0 on BigQuery

TimesFM 3.0 on BigQuery will be moving to a token-based pricing from [Target Enforcement Date, 12/01/2026] onwards, whereby you will be charged for TimesFM 3.0 tokens consumed in your query and for BigQuery slots used/bytes processed for non-model inference parts of the query. (During Preview prior to token billing enforcement, usage is billed in standard BigQuery slots for Enterprise/Enterprise Plus editions or bytes processed for on-demand mode.)

TimesFM 3.0 on BigQuery token computation and pricing is as follows (each data point equals 1 token):

**Input tokens =** S \* (L \* (N\_target + N\_past\_cov) + (L + H) \* N\_fut\_cov)

**Output tokens =** S \* H \* (N\_target + N\_past\_cov)

Where:

- **S** is the number of time series (entities / batches)
- **L** is the history context length (number of past time steps)
- **H** is the forecast horizon length (number of future time steps)
- **N\_target** is the number of target columns
- **N\_past\_cov** is the number of past-only covariate columns
- **N\_fut\_cov** is the number of past and future covariate columns

| Item | Price (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Input tokens | $0.05 / mtok |
| Output tokens | $0.20 / mtok |

### BigQuery ML remote model training, inference, and tuning

BigQuery ML lets customers create a remote model that targets a [Gemini platform foundation model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models#foundation_model_apis), a Gemini platform online prediction endpoint, or a Cloud AI API, for example Cloud AI Vision API.

The pricing for BigQuery ML remote model inference has the following parts:

1. The bytes processed by BigQuery are billed according to standard pricing such as on-demand or editions pricing.
2. In addition, costs are incurred for the remote endpoint as follows:

| Remote Model types | Inference functions | Pricing |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Google models hosted on Gemini platform | **ML.GENERATE\_TEXT**  **ML.GENERATE\_EMBEDDING**  **AI.GENERATE**  **AI.GENERATE\_BOOL**  **AI.GENERATE\_DOUBLE**  **AI.GENERATE\_INT**  **AI.IF, AI.SCORE**  **AI.CLASSIFY** | [Generative AI in Gemini platform batch pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing). |
| Anthropic's Claude models on Google Cloud | **ML.GENERATE\_TEXT** | [Generative AI in Gemini platform pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#claude-models) |
| Open models deployed to Gemini platform | **ML.GENERATE\_TEXT** | [Gemini platform pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) |
| Gemini platform endpoints | **ML.PREDICT** | [Gemini platform pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) |
| Cloud Natural Language API | **ML.UNDERSTAND\_TEXT** | [Cloud Natural Language API pricing](https://cloud.google.com/natural-language/pricing) |
| Cloud Translation API | **ML.TRANSLATE﻿** | [Cloud Translation API pricing](https://cloud.google.com/translate/pricing) |
| Cloud Vision API | **ML.ANNOTATE\_IMAGE** | [Cloud Vision API pricing](https://cloud.google.com/vision/pricing) |
| Document AI API | **ML.PROCESS\_DOCUMENT** | [Document AI API pricing](https://cloud.google.com/vision/pricing) |
| Speech-to-Text API | **ML.TRANSCRIBE** | [Speech-to-Text API pricing](https://cloud.google.com/speech-to-text/pricing) |

For remote endpoint model pricing, you are billed directly by the above services. You may use the billing label billing\_service = 'bigquery\_ml' and the billing label bigquery\_job\_id\_prefix to filter the exact charges.

### LLM supervised tuning costs﻿

When using supervised tuning with remote models over Gemini platform LLMs, costs are calculated based on the following:

- The bytes processed from the training data table specified in the [AS SELECT clause](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model#as_select). These charges are billed from BigQuery to your project.
- The GPU or TPU usage to tune the LLM. These charges are billed from Gemini platform to your project. For more information, see [Gemini platform pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#custom-trained_models).

### BigQuery ML dry run﻿

Due to the nature of the underlying algorithms of some model types and differences in billing, the bytes processed will not be calculated for some model types until after training is completed due to the complexity of calculating the initial estimate.

### BigQuery ML pricing example﻿

BigQuery ML charges are not itemized separately on your billing statement. For current models, if you have BigQuery Editions, BigQuery ML charges are included.

If you are using [on-demand](/bigquery/pricing#bigquery-ml-pricing) pricing, BigQuery ML charges are included in the BigQuery analysis (query) charges.

BigQuery ML jobs that perform inspection, evaluation, and prediction operations incur the same charges as on-demand query jobs. Because CREATE MODEL queries incur different charges, you must calculate CREATE MODEL job costs independently by using the Cloud logging audit logs. Using the audit logs, you can determine the bytes billed by the BigQuery ML service for each BigQuery ML CREATE MODEL job. Then, multiply the bytes billed by the appropriate cost for CREATE MODEL queries in your regional or multi-regional location.

For example, to determine the cost of a query job in the US that includes a BigQuery ML CREATE MODEL statement:

- Open the [Cloud Logging](https://console.cloud.google.com/logs/query) page in the Google Cloud console.
- Verify that the product is set to BigQuery.
- Click the drop-down arrow in the "Filter by label or text search" box and choose **Convert to advanced filter**. This adds the following text to the filter:

resource.type = "bigquery\_resource"

```
xxxxxxxxxx
```

1

```
resource.type = "bigquery_resource"
```

*content\_copy*

- Add the following text on line two below the resource.type line:

protoPayload.serviceData.jobCompletedEvent.job.jobConfiguration.query.statementType="CREATE\_MODEL"

```
xxxxxxxxxx
```

1

```
protoPayload.serviceData.jobCompletedEvent.job.jobConfiguration.query.statementType="CREATE_MODEL"
```

*content\_copy*

- To the right of the **Submit Filter** button, choose the appropriate time frame from the drop-down list. For example, choosing **Last 24 hours** would display BigQuery ML CREATE MODEL jobs completed in the past 24 hours.
- Click **Submit Filter** to display the jobs completed in the given time window.
- After the data is populated, click **View Options** and choose **Modify custom fields**.
- In the **Add custom fields** dialog, enter:

protoPayload.serviceData.jobCompletedEvent.job.jobStatistics.totalBilledBytes

```
xxxxxxxxxx
```

1

```
protoPayload.serviceData.jobCompletedEvent.job.jobStatistics.totalBilledBytes
```

*content\_copy*

- Click **Save** to update the results.
- To calculate the charges for the BigQuery ML CREATE MODEL job, multiply the bytes billed by the [BigQuery ML on-demand price](/bigquery/pricing#bigquery-ml-pricing). In this example, the CREATE MODEL job processed 100873011200 bytes. To calculate the cost of this job in the US multi-regional location, divide the billed bytes by the number of bytes per TiB, and multiply it by the model creation cost:

100873011200 / 1099511627776 x $312.5 = $28.669

**Note:** Currently, Cloud logging metrics are not available for BigQuery ML. When available, Cloud logging metrics will allow you to view BigQuery ML bytes billed in graphs with custom aggregations.

## BI Engine pricing

[BI Engine](https://cloud.google.com/bigquery/docs/bi-engine-intro) accelerates SQL queries by caching BigQuery data in memory. The amount of data stored is constrained by the amount of capacity you purchase. To purchase BI Engine capacity, create a BI Engine reservation in the project where queries will be run.

When BI Engine accelerates a query, the query stage that reads table data is free. Subsequent stages depend on the type of BigQuery pricing you're using:

- For [on-demand pricing](/bigquery/pricing#bigquery-ml-pricing), stages that use BI Engine are charged for 0 scanned bytes. Subsequent stages will not incur additional on-demand charges.
- For [editions pricing](/bigquery/pricing#capacity-compute-pricing), the first stage consumes no BigQuery reservation slots. Subsequent stages use slots from the BigQuery reservation.

BI Engine pricing is as follows:

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Resource | Pricing | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Memory capacity | $0.0416 / 1 gibibyte hour | You are charged per GiB/hour for each project in which you have [reserved capacity](https://cloud.google.com/bigquery/docs/bi-engine-reserve-capacity). |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Editions commitment bundle

When you are using BigQuery [capacity compute pricing](/bigquery/pricing#capacity-compute-pricing) with BigQuery editions commitments, you are eligible to receive a limited amount of BI Engine capacity as part of your editions price, at no extra cost, as shown in the following chart. To receive BI Engine capacity at no additional cost, follow the instructions to [reserve capacity](https://cloud.google.com/bigquery/docs/bi-engine-reserve-capacity) in a project within the same organization as your editions reservation. To ensure a particular project’s BI Engine reservation is discounted toward this bundled capacity, there should be some slots assigned to the project. BI Engine reservation in an 'on-demand analysis' project will not be counted towards the free capacity. Free capacity is shown in your Billing Reports as a normal cost, but it is discounted as a "Spending-Based Discount".

| Number of slots purchased | No-cost, additional BI Engine capacity (GiB) |
| --- | --- |
|  |  |
| --- | --- |
| 100 | 5 |
| 500 | 25 |
| 1000 | 50 |
| 1500 | 75 |
| 2000 | 100 (maximum per organization) |

## Free operations

The following BigQuery operations are free of charge in every location. [Quotas and limits](https://cloud.google.com/bigquery/quotas) apply to these operations.

If you are copying tables across regions, you are charged for [data replication](/bigquery/pricing#data-replication-pricing).

| Operation | Details |
| --- | --- |
|  |  |
| --- | --- |
| Batch load data | You are not charged for batch loading data using the shared slot pool. You can also create a reservation using [editions pricing](/bigquery/pricing#capacity-compute-pricing) for guaranteed capacity. Once the data is loaded into BigQuery, you are charged for storage. For details, see [Batch loading data](https://cloud.google.com/bigquery/docs/batch-loading-data). |
| Copy data | You are not charged for copying a table, but you do incur charges for storing the new table. For more information, see [Copying an existing table](https://cloud.google.com/bigquery/docs/managing-tables#copy-table). |
| Export data | You are not charged for exporting data using the shared slot pool, but you do incur charges for storing the data in Cloud Storage. You can also create a reservation using [editions pricing](/bigquery/pricing#capacity-compute-pricing) for guaranteed capacity. When you use the [EXPORT DATA SQL statement](https://cloud.google.com/bigquery/docs/reference/standard-sql/export-statements#export_data_statement), you are charged for query processing. For details, see [Exporting data](/bigquery/pricing#exporting_data). |
| Delete operations | You are not charged for deleting datasets or tables, deleting individual table partitions, deleting views, or deleting user-defined functions. |

## Free usage tier

As part of the [Google Cloud Free Tier](https://cloud.google.com/free), BigQuery offers some resources free of charge up to a specific limit. These free usage limits are available during and after the free trial period. If you go over these usage limits and are no longer in the free trial period, you will be charged according to the pricing on this page. You can try BigQuery's free tier in the [BigQuery sandbox](https://cloud.google.com/bigquery/docs/sandbox) without a credit card.

| Resource | Monthly free usage limits | Details |
| --- | --- | --- |
|  |  |  |
| --- | --- | --- |
| Storage | The first 10 GiB per month is free. | BigQuery ML models and training data stored in BigQuery are included in the BigQuery storage free tier. |
| Queries (analysis) | The first 1 TiB of query data processed per month is free. | BigQuery [Editions pricing](/bigquery/pricing#capacity-compute-pricing) is also available for high-volume customers that prefer a stable, monthly cost. |

## Flat-rate pricing

**Note:** The BigQuery flat-rate pricing model is no longer offered as of July 5, 2023. It is described here for customers who have existing flat-rate commitments

### Flat-rate compute pricing

When you use the flat-rate compute pricing model, you purchase dedicated query processing capacity, measured in BigQuery [slots](https://cloud.google.com/bigquery/docs/slots). Your queries consume this capacity, and you are not billed for bytes processed. If your capacity demands exceed your committed capacity, BigQuery will queue up queries, and you will not be charged additional fees.

Flat-rate compute pricing:

- Applies to query costs, including BigQuery ML, DML, and DDL statements.
- Does not apply to [storage costs](/bigquery/pricing#storage-pricing) or BI Engine costs.
- Does not apply to streaming inserts and using the BigQuery Storage API.
- Is purchased as a regional resource. Slot [commitments](https://cloud.google.com/bigquery/docs/reservations-intro#commitments) purchased in one region or multi-region cannot be used in another region or multi-region and cannot be moved.
- Is available in per-second (flex), monthly, and annual commitments.
- Can be shared across your entire organization. There is no need to buy slot [commitments](https://cloud.google.com/bigquery/docs/reservations-intro#commitments) for every project.
- Has a 100-slot minimum and is purchased in increments of 100 slots.
- Is billed per second until you cancel the commitment, which can be done at any time after the commitment end date.

### Monthly flat-rate commitments

The following table shows the cost of your monthly flat-rate slot commitment. For more information, see [Monthly commitments](https://cloud.google.com/bigquery/docs/reservations-details#monthly_commitments).

Iowa (us-central1)

- Seoul (AWS) (aws-ap-northeast-2)
- Northern Virginia (AWS) (aws-us-east-1)
- Virginia (Azure) (azure-us-east2)
- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Number of slots | Cost |
| --- | --- |
|  |  |
| --- | --- |
| 100 | $2.739726027 / 1 hour |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Annual flat-rate commitments

The following table shows the cost of your annual flate-rate slot commitment. For more information, see [Annual commitments](https://cloud.google.com/bigquery/docs/reservations-details#annual_commitments).

Iowa (us-central1)

- Seoul (AWS) (aws-ap-northeast-2)
- Northern Virginia (AWS) (aws-us-east-1)
- Virginia (Azure) (azure-us-east2)
- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Number of slots | Cost |
| --- | --- |
|  |  |
| --- | --- |
| 100 | $2.328767123 / 1 hour |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Flex slots: short-term flat-rate commitments

Flex slots are a special commitment type:

- Commitment duration is only 60 seconds.
- You can cancel flex slots any time thereafter.
- You are charged only for the seconds your commitment was deployed.

Flex slots are subject to capacity availability. When you attempt to purchase flex slots, success of this purchase is not guaranteed. However, once your commitment purchase is successful, your capacity is guaranteed until you cancel it. For more information, see [flex slots](https://cloud.google.com/bigquery/docs/reservations-details#flex_slots).

The following table shows the cost of your Flex slot commitment.

Iowa (us-central1)

- Seoul (AWS) (aws-ap-northeast-2)
- Northern Virginia (AWS) (aws-us-east-1)
- Virginia (Azure) (azure-us-east2)
- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Europe (eu)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- US (us)
- Iowa (us-central1)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Number of slots | Cost |
| --- | --- |
|  |  |
| --- | --- |
| 100 | $4.00 / 1 hour |

### BigQuery Omni flat-rate pricing

BigQuery Omni offers flat-rate pricing which provides a predictable cost for queries. To enable flat-rate pricing, use BigQuery Reservations.

When you enroll in flat-rate pricing for BigQuery Omni, you purchase dedicated query processing capacity, measured in slots, on Amazon Web Services or Microsoft Azure. Your queries consume this capacity, and you are not billed for bytes processed.

BigQuery Omni flat-rate pricing:

- Applies to query costs. Does not apply to [storage costs](/bigquery/pricing#storage-pricing).
- Slot [commitments](https://cloud.google.com/bigquery/docs/reservations-intro#commitments) are purchased for a single multi-cloud region. Slots purchased in one region cannot be used in another region.
- Is available in monthly, and annual commitments. Is billed per second until you cancel the commitment, which can be done at any time after the commitment end date.
- Can be shared across your entire organization. There is no need to buy slot [commitments](https://cloud.google.com/bigquery/docs/reservations-intro#commitments) for every project.
- Has a 100-slot minimum and is purchased in increments of 100 slots.

### Monthly flat-rate commitments

The following table shows the cost of your monthly slot commitment. For more information, see [Monthly commitments](https://cloud.google.com/bigquery/docs/reservations-details#monthly_commitments).

Seoul (AWS) (aws-ap-northeast-2)

- Seoul (AWS) (aws-ap-northeast-2)
- Northern Virginia (AWS) (aws-us-east-1)
- Virginia (Azure) (azure-us-east2)

| Number of slots | Cost |
| --- | --- |
|  |  |
| --- | --- |
| 100 | $3.424657534 / 1 hour |

### Annual flat-rate commitments

The following table shows the cost of your annual slot commitment. For more information, see [Annual commitments](https://cloud.google.com/bigquery/docs/reservations-details#annual_commitments).

Seoul (AWS) (aws-ap-northeast-2)

- Seoul (AWS) (aws-ap-northeast-2)
- Northern Virginia (AWS) (aws-us-east-1)
- Virginia (Azure) (azure-us-east2)

| Number of slots | Cost |
| --- | --- |
|  |  |
| --- | --- |
| 100 | $2.910958904 / 1 hour |

### Flex slots: short-term commitments

Flex slots are a special commitment type:

- Commitment duration is only 60 seconds.
- You can cancel flex slots any time thereafter.
- You are charged only for the seconds your commitment was deployed.

Flex slots on BigQuery Omni are subject to capacity availability on AWS or Azure. When you attempt to purchase flex slots, success of this purchase is not guaranteed. However, once your commitment purchase is successful, your capacity is guaranteed until you cancel it. For more information, see [flex slots](https://cloud.google.com/bigquery/docs/reservations-details#flex_slots).

The following table shows the cost of your Flex slot commitment.

Northern Virginia (AWS) (aws-us-east-1)

- Northern Virginia (AWS) (aws-us-east-1)
- Virginia (Azure) (azure-us-east2)

| Number of slots | Cost |
| --- | --- |
|  |  |
| --- | --- |
| 100 | $5.00 / 1 hour |

### BI Engine flat-rate commitment bundle

When you are using BigQuery flat-rate slot commitments, you are eligible to receive a limited amount of BI Engine capacity as part of your flat-rate price, at no extra cost, as shown in the following chart. To receive BI Engine capacity at no additional cost, follow the instructions to [reserve capacity](https://cloud.google.com/bigquery/docs/bi-engine-reserve-capacity) in a project within the same organization as your flat-rate reservation. To ensure a particular project's BI Engine reservation is discounted toward this bundled capacity, there should be some slots assigned to the project. A BI Engine reservation in an on-demand compute project don't counted towards free capacity. Free capacity is shown in your [billing reports](https://cloud.google.com/billing/docs/reports) as a normal cost, but it is discounted as a "Spending-Based Discount".

| Number of slots purchased | No-cost, additional BI Engine capacity (GiB) |
| --- | --- |
|  |  |
| --- | --- |
| 100 | 5 |
| 500 | 25 |
| 1000 | 50 |
| 1500 | 75 |
| 2000 | 100 (maximum per organization) |

## What's next

- For information on analyzing billing data using reports, see [View your billing reports and cost trends](https://cloud.google.com/billing/docs/how-to/reports).
- For information on analyzing your billing data in BigQuery, see [Export Cloud Billing data to BigQuery](https://cloud.google.com/billing/docs/how-to/export-data-bigquery).
- For information about estimating costs, see [Estimating storage and query costs](https://cloud.google.com/bigquery/docs/estimate-costs).
- Read the [BigQuery documentation](https://cloud.google.com/bigquery/docs).
- Get started with [BigQuery](https://cloud.google.com/bigquery/docs/quickstarts).
- Try the [Pricing calculator](https://cloud.google.com/products/calculator).
- Learn about [BigQuery solutions and use cases](https://cloud.google.com/architecture?text=BigQuery).

## Request a custom quote

With Google Cloud's pay-as-you-go pricing, you only pay for the services you use. Connect with our sales team to get a custom quote for your organization.

Contact sales
