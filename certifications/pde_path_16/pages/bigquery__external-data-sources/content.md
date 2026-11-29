# Introduction to external data sources Stay organized with collections Save and categorize content based on your preferences.

Origen: https://docs.cloud.google.com/bigquery/external-data-sources

- On this page
- [Use cases](#use_cases)
- [External data source tables](#external_tables)
  - [BigLake tables](#biglake-tables)
  - [Object tables](#object_tables)
  - [External tables](#non-biglake-tables)
- [Federated queries](#federated_queries)
- [External data source feature comparison](#external_data_source_feature_comparison)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Use cases](#use_cases)
- [External data source tables](#external_tables)
  - [BigLake tables](#biglake-tables)
  - [Object tables](#object_tables)
  - [External tables](#non-biglake-tables)
- [Federated queries](#federated_queries)
- [External data source feature comparison](#external_data_source_feature_comparison)
- [What's next](#whats_next)

# Introduction to external data sources Stay organized with collections Save and categorize content based on your preferences.

External data sources let you query data directly from BigQuery, even
though the data isn't stored in BigQuery storage. For example,
you can analyze data in a different Google Cloud database, in files in
Cloud Storage, or in another cloud product without first migrating it.

This document provides an overview of the ways to query external data,
including BigLake tables, object tables, external tables, and
federated queries, and describes common use cases.

## Use cases

Use cases for external data sources include the following:

- For extract-load-transform (ELT) workloads, loading and cleaning your data
  in one pass and writing the cleaned result into BigQuery
  storage, by using a `CREATE TABLE ... AS SELECT` query.
- Joining BigQuery tables with frequently changing data from
  an external data source. By querying the external data source directly, you
  don't need to reload the data into BigQuery storage every
  time it changes.

## External data source tables

External data source tables are similar to standard BigQuery
tables, in that these tables store their metadata and schema in
BigQuery storage. However, their data resides in an external
source.

External data source tables are contained inside a dataset, and you manage them
in the same way that you manage a standard BigQuery table. For
example, you can
[view the table's properties](/bigquery/docs/tables#get_information_about_tables),
[set access controls](/bigquery/docs/table-access-controls), and so
forth. You can query these tables and in most cases you can join them with
other tables.

There are three kinds of external data source tables:

- BigLake tables
- Object tables
- External tables

### BigLake tables

BigLake tables let you query structured data in
external datastores with access delegation. Access delegation
decouples access to the BigLake table from access to
the underlying datastore. An
[external connection](/bigquery/docs/connections-api-intro)
associated with a service account is used to connect to the datastore. Because
the service account handles retrieving data from the datastore, you only have
to grant users access to the BigLake table. This lets you enforce
fine-grained security at the table level, including
[row-level](/bigquery/docs/row-level-security-intro) and
[column-level](/bigquery/docs/column-level-security-intro) security. For
BigLake tables based on Cloud Storage, you can also use
[dynamic data masking](/bigquery/docs/column-data-masking). To learn more about
multi-cloud analytic solutions using BigLake tables with
Amazon S3 or Blob Storage data, see
[BigQuery Omni](/bigquery/docs/omni-introduction).

For more information, see
[Introduction to BigLake tables](/bigquery/docs/biglake-intro).

### Object tables

Object tables let you analyze unstructured data in
Cloud Storage. You can perform analysis with remote functions or
perform inference by using BigQuery ML, and then join the results of
these operations with the rest of your structured data in BigQuery.

Like BigLake tables, object tables use access delegation,
which decouples access to the object table from access to the
Cloud Storage objects. An
[external connection](/bigquery/docs/working-with-connections)
associated with a service account is used to connect to Cloud Storage,
so you only have to grant users access to the object table. This lets you
enforce [row-level](/bigquery/docs/row-level-security-intro) security and manage
which objects users have access to.

For more information, see
[Introduction to object tables](/bigquery/docs/object-table-introduction).

### External tables

External tables let you query structured data in external datastores. To query
an external table, you must have permissions to both the external table and the
external data source. For example, to query an external table that uses a data
source in Cloud Storage, you must have the following permissions:

- `bigquery.tables.getData`
- `bigquery.jobs.create`
- `storage.buckets.get`
- `storage.objects.get`

For more information, see
[Introduction to external tables](/bigquery/docs/external-tables).

## Federated queries

Federated queries let you send a query statement to AlloyDB, Spanner, or Cloud SQL databases
and get the result back as a temporary table. Federated queries use the
BigQuery Connection API to establish a connection with AlloyDB, Spanner, or Cloud SQL.
In your query, you use the `EXTERNAL_QUERY` function to send a
query statement to the external database, using that database's SQL dialect.
The results are converted to GoogleSQL data types.

For more information, see
[Introduction to federated queries](/bigquery/docs/federated-queries-intro).

## External data source feature comparison

The following table compares the behavior of external data sources:

|  | **BigLake tables** | **Object tables** | **External tables** | **Federated queries** |
| --- | --- | --- | --- | --- |
| **Uses access delegation** | Yes, through a service account | Yes, through a service account | No | Yes, through a database user account (Cloud SQL only) |
| **Can be based on multiple source URIs** | Yes | Yes | Yes (Cloud Storage only) | Not applicable |
| **Row mapping** | Rows represent file content | Rows represent file metadata | Rows represent file content | Not applicable |
| **Accessible by other data processing tools by using connectors** | Yes (Cloud Storage only) | No | Yes | Not applicable |
| **Can be joined to other BigQuery tables** | Yes (Cloud Storage only) | Yes | Yes | Yes |
| **Can be accessed as a temporary table** | Yes (Cloud Storage only) | No | Yes | Yes |
| **Works with Amazon S3** | [Yes](/bigquery/docs/omni-aws-introduction) | No | No | No |
| **Works with Azure Storage** | [Yes](/bigquery/docs/omni-azure-introduction) | No | No | No |
| **Works with Bigtable** | No | No | [Yes](/bigquery/docs/external-data-bigtable) | No |
| **Works with Spanner** | No | No | No | [Yes](/bigquery/docs/spanner-federated-queries) |
| **Works with Cloud SQL** | No | No | No | [Yes](/bigquery/docs/cloud-sql-federated-queries) |
| **Works with Google Drive** | No | No | [Yes](/bigquery/docs/external-data-drive) | No |
| **Works with Cloud Storage** | [Yes](/bigquery/docs/query-cloud-storage-using-biglake) | [Yes](/bigquery/docs/object-tables) | [Yes](/bigquery/docs/external-data-cloud-storage) | No |

## What's next

- Learn more about [BigLake tables](/bigquery/docs/biglake-intro).
- Learn more about [object tables](/bigquery/docs/object-table-introduction)
- Learn more about [external tables](/bigquery/docs/external-tables).
- Learn more about [federated queries](/bigquery/docs/federated-queries-intro).
- Learn about [BigQuery pricing](https://cloud.google.com/bigquery/pricing#on_demand_pricing).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
