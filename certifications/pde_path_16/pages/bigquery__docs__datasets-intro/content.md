# Introduction to datasets Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/datasets-intro

- On this page
- [Datasets](#datasets)
- [Location](#dataset_location)
- [Cross-region dataset replication](#cross-region_dataset_replication)
- [Managed disaster recovery](#managed_disaster_recovery)
- [Data retention](#data_retention)
- [Storage billing models](#dataset_storage_billing_models)
- [External datasets](#external_datasets)
- [Limitations](#dataset_limitations)
- [Quotas](#dataset_quotas)
- [Pricing](#dataset_pricing)
- [Security](#dataset_security)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Datasets](#datasets)
- [Location](#dataset_location)
- [Cross-region dataset replication](#cross-region_dataset_replication)
- [Managed disaster recovery](#managed_disaster_recovery)
- [Data retention](#data_retention)
- [Storage billing models](#dataset_storage_billing_models)
- [External datasets](#external_datasets)
- [Limitations](#dataset_limitations)
- [Quotas](#dataset_quotas)
- [Pricing](#dataset_pricing)
- [Security](#dataset_security)
- [What's next](#whats_next)

# Introduction to datasets Stay organized with collections Save and categorize content based on your preferences.

BigQuery datasets let you organize and control access to your
tables and views. You can also use datasets to specify storage locations, manage
retention policies, configure cross-region replication and disaster recovery,
set default table properties, and connect to external data sources.

## Datasets

A dataset is contained within a specific [project](/docs/overview#projects). Datasets
are top-level containers that are used to organize and control access to your
[tables](/bigquery/docs/tables) and [views](/bigquery/docs/views). A table
or view must belong to a dataset, so you need to create at least one dataset before
[loading data into BigQuery](/bigquery/loading-data-into-bigquery).
Use the format `projectname.datasetname` to fully qualify a dataset name when
using GoogleSQL, or the format `projectname:datasetname` to fully qualify
a dataset name when using the bq command-line tool.

## Location

You specify a location for storing your BigQuery data when you
create a dataset. For a list of BigQuery dataset locations, see
[BigQuery locations](/bigquery/docs/locations). BigQuery
stores your data in the selected location
in accordance with the [Service Specific Terms](https://cloud.google.com/terms/service-terms).
For example, if you choose `EU` or an EU-based region for the dataset
location, your Core BigQuery Customer Data resides in the EU.

After you create the dataset, its location cannot be changed directly.
However, you can use
[cross-region dataset replication](/bigquery/docs/data-replication#migrate_datasets)
to replicate the dataset to a different location and promote the secondary
replica,
[copy datasets to different locations](/bigquery/docs/copying-datasets), or
manually [move (recreate) the dataset in a different
location](/bigquery/docs/managing-datasets#recreate-dataset).

If you don't [explicitly specify a location](/bigquery/docs/locations#specify_locations),
the location is determined in one of the following ways:

- The location of the datasets referenced in the request. For example, if a
  query references a table or view in a dataset stored in the
  `asia-northeast1` region, the query job runs in `asia-northeast1`.
- The region specified for a connection referenced in a request.
- The location of a destination table.

If the location isn't explicitly specified, and it can't be determined from the
resources in the request, the default location is used. If default location
isn't set, the job runs in the `US` multi-region.

## Cross-region dataset replication

With BigQuery [cross-region dataset replication](/bigquery/docs/data-replication),
you can set up automatic asynchronous replication of a dataset between two
different regions or multi-regions. Dataset replication provides
geo-redundancy, lets you run read queries against the secondary replica in
another region, and lets you migrate datasets across regions. For more
information, see
[Cross-region dataset replication](/bigquery/docs/data-replication).

## Managed disaster recovery

For business continuity during total regional outages, you can configure
BigQuery
[managed disaster recovery](/bigquery/docs/managed-disaster-recovery).
Managed disaster recovery pairs
[cross-region dataset replication](/bigquery/docs/data-replication) with
[Enterprise Plus edition](/bigquery/docs/editions-intro) failover
reservations to manage both storage and compute failover. It offers both hard
failover for regional outages and soft failover for synchronized maintenance.
For more information, see
[Managed disaster recovery](/bigquery/docs/managed-disaster-recovery) and
[Migrate to managed disaster recovery](/bigquery/docs/disaster-recovery-migration).

## Data retention

Datasets use [time travel](/bigquery/docs/time-travel#time_travel) in
conjunction with the [fail-safe period](/bigquery/docs/time-travel#fail-safe)
to retain deleted and modified data. By default, the time travel window is
7 days, but you can configure it from 2 to 7 days. Time travel lets you query
historical data at a point in time or restore deleted or expired tables and
datasets. After the time travel window ends, data enters an unconfigurable 7-day
fail-safe period for emergency recovery by Cloud Customer Care. For more
information, see
[Data retention with time travel and fail-safe](/bigquery/docs/time-travel).

## Storage billing models

BigQuery offers two storage billing models: **logical**
(uncompressed) and **physical** (compressed).

Changing your storage billing model only changes the metering configuration. It
does not involve data migration, file format conversion, or any infrastructure
changes. Your data is always stored in the same compressed physical format.
Changing this setting has no impact on query performance, latency, or
integration with other applications, such as Looker.

The model you select determines only how your stored bytes are measured and
priced according to [storage pricing](https://cloud.google.com/bigquery/pricing#storage):

- **Logical billing:** You are billed based on the uncompressed size of the
  data. This is the default model.
- **Physical billing:** You are billed based on the compressed size of the
  data on disk.

Whichever billing model you choose, your data is stored as physical bytes.

You set the storage billing model at the dataset level.
If you don't specify a storage billing model when you create a dataset, it
defaults to using logical storage billing. However, you can
[change a dataset's storage billing model](/bigquery/docs/updating-datasets#update_storage_billing_models)
after you create it. If you change a dataset's storage
billing model, you must wait 14 days before you can change the storage billing
model again.

When you change a dataset's billing model, it takes 24 hours for the
change to take effect. Any tables or table partitions in long-term storage
are not reset to active storage when you change a dataset's billing model.
Query performance and query latency are not affected by changing a dataset's
billing model.

Datasets use [time travel](/bigquery/docs/time-travel#time_travel) and
[fail-safe](/bigquery/docs/time-travel#fail-safe) storage for data retention.
Time travel and fail-safe storage are charged separately at active storage rates
when you use physical storage billing, but are included in the base rate you are
charged when you use logical storage billing. You can modify the time travel
window you use for a dataset in order to balance physical storage costs with
data retention. You can't modify the fail-safe window. For more information
about dataset data retention, see
[Data retention with time travel and fail-safe](/bigquery/docs/time-travel).
For more information on forecasting your storage costs, see
[Forecast storage billing](/bigquery/docs/information-schema-table-storage#forecast_storage_billing).

You can't enroll a dataset in physical storage billing if your organization has
any existing legacy
[flat-rate slot commitments](/bigquery/docs/reservations-commitments-legacy)
located in the same region as the dataset. This doesn't apply to commitments
purchased with a [BigQuery edition](/bigquery/docs/editions-intro).

## External datasets

In addition to BigQuery datasets, you can create external datasets, which are links to external data sources:

- [Spanner external dataset](/bigquery/docs/spanner-external-datasets)
- [AWS Glue federated dataset](/bigquery/docs/glue-federated-datasets)

*External datasets* are also known as *federated datasets*; both terms are used interchangeably.

Once created, external datasets contain tables from a referenced external data source. Data from these tables aren't copied into BigQuery, but queried every time they are used. For more information, see [Spanner federated queries](/bigquery/docs/spanner-federated-queries).

## Limitations

BigQuery datasets are subject to the following limitations:

- The [dataset location](/bigquery/docs/locations) can only be set at creation
  time. After a dataset is created, its location cannot be changed.
- All tables that are referenced in a query must be stored in datasets in the
  same location.
- External datasets don't support table expiration, replicas, time travel, default collation, default rounding mode, or the option to enable or disable case-insensitive table names.
- When [you copy a table](/bigquery/docs/managing-tables#copy-table), the
  datasets that contain the source table and destination table must reside in
  the same location.
- Dataset names must be unique for each project.
- If you change a dataset's
  [storage billing model](#dataset_storage_billing_models), you must wait 14
  days before you can change the storage billing model again.
- You can't enroll a dataset in physical storage billing if you have any
  existing legacy
  [flat-rate slot commitments](/bigquery/docs/reservations-commitments-legacy)
  located in the same region as the dataset.

## Quotas

For more information on dataset quotas and limits, see
[Quotas and limits](/bigquery/quotas#dataset_limits).

## Pricing

You are not charged for creating, updating, or deleting a dataset.

For more information on BigQuery pricing, see [Pricing](https://cloud.google.com/bigquery/pricing).

## Security

To control access to datasets in BigQuery, see
[Controlling access to datasets](/bigquery/docs/control-access-to-resources-iam).
For information about data encryption, see [Encryption at rest](/bigquery/docs/encryption-at-rest).

## What's next

- For more information on creating datasets, see [Creating datasets](/bigquery/docs/datasets).
- For more information on listing and inspecting datasets, see
  [List datasets](/bigquery/docs/listing-datasets).
- For more information on assigning access controls to datasets, see
  [Controlling access to datasets](/bigquery/docs/dataset-access-controls).
- For more information on replicating datasets across regions, see
  [Cross-region dataset replication](/bigquery/docs/data-replication).
- For more information on configuring disaster recovery, see
  [Managed disaster recovery](/bigquery/docs/managed-disaster-recovery).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
