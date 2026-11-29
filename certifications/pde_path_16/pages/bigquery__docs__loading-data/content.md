# Introduction to loading data Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/loading-data

- On this page
- [Methods of loading or accessing external data](#methods)
- [Other ways to acquire data](#alternatives)
  - [Run queries on public data](#public-data)
  - [Run queries on shared data](#shared-data)
  - [Run queries with log data](#log-data)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Methods of loading or accessing external data](#methods)
- [Other ways to acquire data](#alternatives)
  - [Run queries on public data](#public-data)
  - [Run queries on shared data](#shared-data)
  - [Run queries with log data](#log-data)
- [What's next](#whats_next)

# Introduction to loading data Stay organized with collections Save and categorize content based on your preferences.

BigQuery lets you load data from various sources so that you can store
and analyze your datasets in BigQuery storage. The two common
approaches to data integration are to extract, load, and transform (ELT) or to
extract, transform, load (ETL) data.

For an overview of ELT and ETL approaches, see
[Introduction to loading, transforming, and exporting data](/bigquery/docs/load-transform-export-intro).

## Methods of loading or accessing external data

In the BigQuery page, in the
[**Add data** dialog](/bigquery/docs/bigquery-web-ui#studio-overview), you can view all
available methods to load data into BigQuery or access data from
BigQuery. Choose one of the following options based on your use
case and data sources:

| Loading method | Description |
| --- | --- |
| **Batch load** | This method is suitable for batch loading large volumes of data from a variety of sources.   For batch or incremental loading of data from Cloud Storage and other supported data sources, we recommend using the [BigQuery Data Transfer Service](/bigquery/docs/dts-introduction).   With the BigQuery Data Transfer Service, to automate data loading pipelines into BigQuery, you can schedule load jobs. You can schedule one-time or batch data transfers at regular intervals (for example, daily or monthly). To ensure that your BigQuery data is always current, you can monitor and log your transfers.   For a list of data sources supported by the BigQuery Data Transfer Service, see [Supported data sources](/bigquery/docs/dts-introduction#supported_data_sources). |
| **Streaming load** | This method enables loading data in near real time from messaging systems.   To stream data into BigQuery, you can use a BigQuery subscription in [Pub/Sub](/pubsub/docs/overview). Pub/Sub can handle high throughput of data loads into BigQuery. It supports real-time data streaming, loading data as it's generated. For more information, see [BigQuery subscriptions](/pubsub/docs/bigquery). |
| **Change Data Capture (CDC)** | This method enables replicating data from databases to BigQuery in near real time.   [Datastream](/datastream/docs/overview) can stream data from databases to BigQuery data with near real-time replication. Datastream leverages CDC capabilities to track and replicate row-level changes from your data sources.   For a list of data sources supported by Datastream, see [Sources](/datastream/docs/sources). |
| **Federation to external data sources** | This method enables access to external data without loading it into BigQuery.   BigQuery supports accessing select [external data sources](/bigquery/docs/external-data-sources) through Cloud Storage and federated queries. The advantage of this method is that you don't need to load the data before transforming it for subsequent use. You can perform the transformation by running `SELECT` statements over the external data. |

You can also use the following programmatic methods to load the data:

| Loading method | Description |
| --- | --- |
| **Batch load** | You can [load data from Cloud Storage or from a local file](/bigquery/docs/batch-loading-data) by creating a load job.   If your source data changes infrequently, or you don't need continuously updated results, load jobs can be a less expensive, less resource-intensive way to load your data into BigQuery.    The loaded data can be in Avro, CSV, JSON, ORC, or Parquet format. To create the load job, you can also use the [`LOAD DATA`](/bigquery/docs/reference/standard-sql/load-statements) SQL statement.   Popular open source systems, such as [Spark](/dataproc/docs/tutorials/bigquery-connector-spark-example) and various [ETL partners](/bigquery/docs/bigquery-ready-partners#etl-data-integration), also support batch loading data into BigQuery.   To optimize batch loading into tables to avoid reaching the daily load limit, see [Optimize load jobs](/bigquery/docs/optimize-load-jobs). |
| **Streaming load** | If you must support custom streaming data sources, or preprocess data before streaming it with large throughput into BigQuery, use [Dataflow](/dataflow/docs).   For more information about loading from Dataflow to BigQuery, see [Write from Dataflow to BigQuery](/dataflow/docs/guides/write-to-bigquery).   You can also directly use the [BigQuery Storage Write API (gRPC)](/bigquery/docs/write-api).   To optimize streaming into tables to avoid reaching the daily load limit, see [Optimize load jobs](/bigquery/docs/optimize-load-jobs). |

[Cloud Data Fusion](/data-fusion/docs/concepts/overview) can help facilitate your ETL process. BigQuery also works with
[third-party partners that transform and load data into BigQuery](/bigquery/docs/bigquery-ready-partners#etl-data-integration).

BigQuery lets you create external connections to query data that's
stored outside of BigQuery in Google Cloud services like
Cloud Storage or Spanner, or in third-party sources like
Amazon Web Services (AWS) or Microsoft Azure. These external connections use the
BigQuery Connection API. For more information, see [Introduction to connections](/bigquery/docs/connections-api-intro).

## Other ways to acquire data

You can run queries on data without loading it into BigQuery
yourself. The following sections describe some alternatives.

The following list describes some of the alternatives:

### Run queries on public data

Public datasets are datasets stored in BigQuery and shared with
the public. For more information, see
[BigQuery public datasets](/bigquery/public-data).

### Run queries on shared data

To run queries on a BigQuery dataset that someone has shared
with you, see
[Introduction to BigQuery sharing (formerly Analytics Hub)](/bigquery/docs/analytics-hub-introduction). Sharing is a data
exchange platform that enables data sharing.

### Run queries with log data

You can run queries on logs without creating additional load jobs:

- **Cloud Logging** lets you
  [route logs to a BigQuery destination](/logging/docs/export/configure_export).
- **Observability Analytics** lets you
  [run queries that analyze your log data](/logging/docs/log-analytics#analytics).

## What's next

- Learn how to
  [prepare data](/bigquery/docs/data-prep-introduction) with Gemini in
  BigQuery.
- Learn more about transforming data with
  [Dataform](/dataform/docs/overview).
- Learn more about monitoring load jobs in the
  [jobs explorer](/bigquery/docs/admin-jobs-explorer) and
  [BigQuery metrics](/monitoring/api/metrics_gcp_a_b#gcp-bigquery).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-28 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-28 UTC."],[],[]]
