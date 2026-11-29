# Work with change history Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/change-history

- On this page
- [Required permissions](#required_permissions)
- [Change history functions](#change_history_functions)
- [Pricing and costs](#pricing_and_costs)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Required permissions](#required_permissions)
- [Change history functions](#change_history_functions)
- [Pricing and costs](#pricing_and_costs)

# Work with change history Stay organized with collections Save and categorize content based on your preferences.

BigQuery change history lets you track the history of
changes to a BigQuery table. You can use GoogleSQL
[functions](/bigquery/docs/reference/standard-sql/table-functions-built-in)
to see particular types of changes made during a specified time range, so
that you can process incremental changes made to a table. Understanding what
changes have been made to a table can help you do things like incrementally
maintain a table replica outside of BigQuery while avoiding
costly copies.

## Required permissions

To view the change history on a table, you need the `bigquery.tables.getData`
permission on that table. The following predefined Identity and Access Management (IAM)
roles include this permission:

- `roles/bigquery.dataViewer`
- `roles/bigquery.dataEditor`
- `roles/bigquery.dataOwner`
- `roles/bigquery.admin`

If a table has, or has had,
[row-level access policies](/bigquery/docs/row-level-security-intro), then only
a table administrator can access historical data for the table. The
`bigquery.rowAccessPolicies.overrideTimeTravelRestrictions` permission is
required on the table and is included in the predefined `roles/bigquery.admin`
IAM role.

If a table has column-level security, you can only view the
change history on the columns that you have access to.

To view the `APPENDS` change history on
[Apache Iceberg managed tables](/bigquery/docs/biglake-iceberg-tables-in-bigquery),
you also need the following permissions:

- `bigquery.connections.delegate` permission on the Google Cloud resource
  connection associated with the table, which is included in the
  [BigQuery Connection User (`roles/bigquery.connectionUser`)](/iam/docs/roles-permissions/bigquery#bigquery.connectionUser)
  role
- [`roles/storage.objectUser`](/storage/docs/access-control/iam-roles#storage.objectUser)
  and `roles/storage.legacyBucketReader` roles granted to the connection's
  service account on the underlying Cloud Storage bucket

For more information, see
[Work with change history in Lakehouse](/lakehouse/docs/change-history).

## Change history functions

You can use the following functions to understand a table's change history:

- [`APPENDS`](/bigquery/docs/reference/standard-sql/time-series-functions#appends):
  returns all rows appended to a table for given time range.

  The following operations add rows to the `APPENDS` change history:

  - [`CREATE TABLE` DDL statement](/bigquery/docs/reference/standard-sql/data-definition-language#create_table_statement)
  - [`INSERT` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#insert_statement)
  - [Data appended as part of a `MERGE` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#merge_statement)
  - [Loading data](/bigquery/docs/loading-data) into BigQuery
  - [Streaming ingestion](/bigquery/docs/write-api)
- [`CHANGES`](/bigquery/docs/reference/standard-sql/time-series-functions#changes):
  returns all rows that have changed in a table for a given time range. To use
  the `CHANGES` function on a table, you must set the table's
  [`enable_change_history` option](/bigquery/docs/reference/standard-sql/data-definition-language#table_option_list)
  to `TRUE`.

  The following operations add rows to the `CHANGES` change history:

  - [`CREATE TABLE` DDL statement](/bigquery/docs/reference/standard-sql/data-definition-language#create_table_statement)
  - [`INSERT` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#insert_statement)
  - [Data appended or changed as part of a `MERGE` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#merge_statement)
  - [`UPDATE` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#update_statement)
  - [`DELETE` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#delete_statement)
  - [Loading data](/bigquery/docs/loading-data) into BigQuery
  - [Streaming ingestion](/bigquery/docs/write-api)
  - [`TRUNCATE TABLE` DML statement](/bigquery/docs/reference/standard-sql/dml-syntax#truncate_table_statement)
  - [Jobs](/bigquery/docs/reference/rest/v2/Job) configured with a `writeDisposition` of `WRITE_TRUNCATE`
  - Individual [table partition deletions](/bigquery/docs/managing-partitioned-tables#delete_a_partition)

## Pricing and costs

Calling change history functions
incurs [BigQuery compute costs](https://cloud.google.com/bigquery/pricing#analysis_pricing_models).
Both the `APPENDS` and `CHANGES` functions require processing all data written
to the table within the specified time range. This processing applies to all
writes, including both append and mutation operations.
Setting a table's [`enable_change_history` option](/bigquery/docs/reference/standard-sql/data-definition-language#table_option_list) to `FALSE` does not reduce the data processed by `APPENDS`.

When you set the
[`enable_change_history` option](/bigquery/docs/reference/standard-sql/data-definition-language#table_option_list)
on a table to `TRUE` in order to use the `CHANGES` function,
BigQuery stores table change metadata. This stored metadata
incurs additional [BigQuery storage costs](https://cloud.google.com/bigquery/pricing#storage)
and [BigQuery compute costs](https://cloud.google.com/bigquery/pricing#analysis_pricing_models).
The amount billed depends on the number and type of changes made to the table,
and is typically small. Tables that have many change operations, especially
large deletions, are the most likely to incur noticeable costs.

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-02 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-02 UTC."],[],[]]
