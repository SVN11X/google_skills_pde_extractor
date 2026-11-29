# Default connection overview Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/default-connections

- On this page
- [Supported resources and SQL clauses](#supported-resources)
- [Before you begin](#before_you_begin)
  - [Required roles and permissions](#required_roles_and_permissions)
- [Configure the default connection](#configure_the_default_connection)
- [Set the default connection for a project](#configure-default-connection)
- [Permissions provisioning for the default connection](#permissions-provisioning)
- [Create external tables using CONNECTION DEFAULT](#create-table)
  - [Example: Create a Cloud Storage BigLake table](#example-biglake-table)
  - [Example: Create an object table with a default connection](#example-object-table)
  - [Example: Create a Iceberg managed tables with a default connection](#example-iceberg-table)
- [Create remote models using REMOTE WITH CONNECTION DEFAULT](#create-model)
  - [Example: Create a remote model over an Agent Platform model](#example-remote-model)
  - [Example: Create a remote model over a Cloud AI service](#example-remote-model-service)
  - [Example: Create a remote model with an HTTPS endpoint](#example-remote-model-https)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Supported resources and SQL clauses](#supported-resources)
- [Before you begin](#before_you_begin)
  - [Required roles and permissions](#required_roles_and_permissions)
- [Configure the default connection](#configure_the_default_connection)
- [Set the default connection for a project](#configure-default-connection)
- [Permissions provisioning for the default connection](#permissions-provisioning)
- [Create external tables using CONNECTION DEFAULT](#create-table)
  - [Example: Create a Cloud Storage BigLake table](#example-biglake-table)
  - [Example: Create an object table with a default connection](#example-object-table)
  - [Example: Create a Iceberg managed tables with a default connection](#example-iceberg-table)
- [Create remote models using REMOTE WITH CONNECTION DEFAULT](#create-model)
  - [Example: Create a remote model over an Agent Platform model](#example-remote-model)
  - [Example: Create a remote model over a Cloud AI service](#example-remote-model-service)
  - [Example: Create a remote model with an HTTPS endpoint](#example-remote-model-https)
- [What's next](#whats_next)

# Default connection overview Stay organized with collections Save and categorize content based on your preferences.

A default [Cloud resource
connection](/bigquery/docs/create-cloud-resource-connection)
in BigQuery lets you create external tables and BigQuery ML
remote models without specifying individual connection details or managing
service account permissions each time. After you configure a
default connection for a project, users can reference it by specifying the
`DEFAULT` keyword in SQL statements.

## Supported resources and SQL clauses

BigQuery supports default connections in the following resources:

- [Cloud Storage BigLake tables](/bigquery/docs/create-cloud-storage-table-biglake)
- [Object tables](/bigquery/docs/object-tables)
- [Apache Iceberg managed tables](/bigquery/docs/biglake-iceberg-tables-in-bigquery#create-iceberg-tables)
- [Remote models](/bigquery/docs/bqml-introduction#remote_models)

To use the default connection, specify the `DEFAULT` keyword in the following
SQL clauses:

- The `WITH CONNECTION` clause of a [`CREATE EXTERNAL TABLE` statement](/bigquery/docs/reference/standard-sql/data-definition-language#create_external_table_statement)
- The `REMOTE WITH CONNECTION` clause of a [`CREATE MODEL` statement](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model)
  for a remote model

## Before you begin

Enable the BigQuery Connection API, if it is not already enabled.

**Roles required to enable APIs**

To enable APIs, you need the `serviceusage.services.enable` permission. If you
created the project, then you likely already have this permission through the
Owner role (`roles/owner`). Otherwise, you can get this permission through the
Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
[Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

[Enable the API](https://console.cloud.google.com/apis/enableflow?apiid=bigqueryconnection.googleapis.com)

### Required roles and permissions

To work with default connections, use the following Identity and Access Management (IAM)
roles:

- Use the default connection: BigQuery Connection User
  (`roles/bigquery.connectionUser`) on your project
- Set the default connection: BigQuery Connection Admin (`roles/bigquery.connectionAdmin`)
  on your project
- If it is necessary to grant permissions to the service account of a default
  connection:

  - If the default connection is used to create external tables: Storage
    Admin (`roles/storage.admin`) on any Cloud Storage buckets used by the
    external tables.
  - If the default connection is used to create remote models: Project IAM
    Admin (`roles/resourcemanager.projectIamAdmin`) on the project that contains
    the Gemini Enterprise Agent Platform endpoint. For the following
    types of remote models, this is the current project:

    - Remote models over Cloud AI services.
    - Remote models over Google or partner models that you created by
      specifying the model name as an endpoint.

    For all other remote models, this is the project that contains the
    Agent Platform endpoint to which the
    target model is deployed.

    If you use the remote model to analyze unstructured data from an object
    table, and the Cloud Storage bucket that you use in the object
    table is in a different project than your Agent Platform
    endpoint, you must also have Storage Admin (`roles/storage.admin`) on the
    Cloud Storage bucket used by the object table.

  You only need these roles if you are an administrator configuring a
  connection for use as the default connection, or a user who is using a
  default connection that has not yet had the appropriate role granted to its
  service account. For more information, see [Configure the default
  connection](/bigquery/docs/default-connections#configure_the_default_connection).

These predefined roles contain the permissions required to perform the tasks in
this document. To see the exact permissions that are required, expand the
**Required permissions** section:

#### Required permissions

- Use the default connection: `bigquery.connections.use`
- Create a connection: `bigquery.connections.*`
- Set the default connection: `bigquery.config.*`
- Set service account permissions for a default connection that is used
  to create external tables: `storage.buckets.getIamPolicy` and
  `storage.buckets.setIamPolicy`
- Set service account permissions for a default connection that is used
  to create remote models:
  - `resourcemanager.projects.getIamPolicy` and
    `resourcemanager.projects.setIamPolicy`
  - If the default connection is used with a remote model that processes
    unstructured data from an object table,
    `storage.buckets.getIamPolicy` and
    `storage.buckets.setIamPolicy`

You might also be able to get these permissions with [custom roles](/iam/docs/creating-custom-roles)
or other [predefined roles](/iam/docs/roles-overview#predefined).

## Configure the default connection

To configure the default connection for the first time, use one of the
following methods:

- Create a connection, grant appropriate roles to the connection's service
  account, and then set the connection as the default connection.

  The user creating and configuring the default connection needs the BigQuery
  Admin role and the Storage Admin or Project IAM Admin role, as
  appropriate. The default connection user needs the BigQuery Connection User
  role.
- Create a connection and then set it as the default connection. The service
  [grants appropriate roles](#permissions-provisioning) to the default
  connection's service account when the default connection is used.

  The user creating and setting the default connection needs the BigQuery Admin
  role. The default connection user needs the BigQuery Connection User role
  and the Storage Admin or Project IAM Admin role, as appropriate.
- Specify the `DEFAULT` keyword in a supported statement. The service
  creates a connection, grants appropriate roles to the connection's service
  account, and then sets the connection as the default connection.

  The default connection user needs the BigQuery Admin role and the Storage
  Admin or Project IAM Admin role, as appropriate.
- When the default connection is missing, BigQuery creates a
  new connection with the following properties:

  - **Region:** The same region as the dataset.
  - **Name:** `__default_cloudresource_connection__`
  - **Type:** `CLOUD_RESOURCE`

**Important:** Use of a default connection can extend additional privileges
to users. For example, if an administrator uses the default connection
to create an object table, the default connection's service account is granted
the Storage Legacy Bucket Reader and Storage Legacy Object Reader roles on the
appropriate Cloud Storage bucket. Any user that has been granted
access to use the connection can then also access that Cloud Storage
bucket with the permissions granted to these roles.

## Set the default connection for a project

Set the default Cloud resource connection for the project by using the
[`ALTER PROJECT SET OPTIONS` DDL statement](/bigquery/docs/reference/standard-sql/data-definition-language#alter_project_set_options_statement).

The following example sets the default connection for the project:

```
  ALTER PROJECT PROJECT_ID
  SET OPTIONS (
    `region-REGION.default_cloud_resource_connection_id` = CONNECTION_ID);
```

Replace the following:

- `PROJECT_ID`: the ID of the project where you're setting
  the default connection.
- `REGION`: the region of the connection.
- `CONNECTION_ID`: the ID or name of the connection to use
  as the default for tables and models. Only specify the connection
  ID or name, and exclude the project ID and region prefixes attached to the
  name or ID.

For more information about configuring a default connection for a project, see
[Manage default configurations](/bigquery/docs/default-configuration).

## Permissions provisioning for the default connection

When you use the default connection to create an external table or remote model,
Google Cloud grants the default connection's service account the
appropriate roles if the service account doesn't already have them. This action
fails if you don't have administrative privileges on the Cloud Storage or
Agent Platform resource used by the external table or remote model.

The following roles are granted to the default connection's service account:

| Type of table or model | Remote resource | Roles assigned to the connection's service account |
| --- | --- | --- |
| [Cloud Storage BigLake table](/bigquery/docs/create-cloud-storage-table-biglake) | Cloud Storage | `roles/storage.legacyBucketReader`  `roles/storage.legacyObjectReader` |
| [Object Table](/bigquery/docs/object-tables) | Cloud Storage | `roles/storage.legacyBucketReader`  `roles/storage.legacyObjectReader` |
| [Iceberg managed tables](/bigquery/docs/biglake-iceberg-tables-in-bigquery#create-iceberg-tables) | Cloud Storage | `roles/storage.legacyBucketWriter`  `roles/storage.legacyObjectOwner` |
| [BigQuery ML remote models over Gemini Enterprise Agent Platform models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https) | Google owned models | `roles/aiplatform.user` |
| Deployable to an endpoint from Model Garden |
| User models |
| Fine tuned models | `roles/aiplatform.serviceAgent` |
| [BigQuery ML remote models over Cloud AI services](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) | Document processor | `roles/documentai.apiUser` |
| Speech recognizer | `roles/speech.serviceAgent` |
| Cloud NLP | `roles/serviceusage.serviceUsageConsumer` |
| Cloud Vision | `roles/serviceusage.serviceUsageConsumer` |
| Cloud Translation | `roles/cloudtranslate.user` |

## Create external tables using `CONNECTION DEFAULT`

The following examples show how to create external tables by specifying
`WITH CONNECTION DEFAULT` in BigQuery.

### Example: Create a Cloud Storage BigLake table

The following SQL expression creates a
[Cloud Storage BigLake table](/bigquery/docs/create-cloud-storage-table-biglake)
with a default connection:

```
CREATE EXTERNAL TABLE PROJECT_ID.DATASET.EXTERNAL_TABLE_NAME
WITH CONNECTION DEFAULT
OPTIONS (
  format = 'TABLE_FORMAT',
  uris = ['BUCKET_PATH']);
```

### Example: Create an object table with a default connection

The following SQL expression creates an
[object table](/bigquery/docs/object-tables) with a default
connection:

```
CREATE EXTERNAL TABLE PROJECT_ID.DATASET.EXTERNAL_TABLE_NAME
WITH CONNECTION DEFAULT
OPTIONS (
  object_metadata = 'SIMPLE'
  uris = ['BUCKET_PATH']);
```

### Example: Create a Iceberg managed tables with a default connection

The following SQL expression creates a
[Iceberg managed tables](/bigquery/docs/biglake-iceberg-tables-in-bigquery#create-iceberg-tables)
with a default connection:

```
CREATE TABLE `myproject.tpch_clustered.nation` (
  n_nationkey integer,
  n_name string,
  n_regionkey integer,
  n_comment string)
CLUSTER BY n_nationkey
WITH CONNECTION DEFAULT
OPTIONS (
  file_format = 'PARQUET',
  table_format = 'ICEBERG',
  storage_uri = 'gs://mybucket/warehouse/nation');
```

## Create remote models using `REMOTE WITH CONNECTION DEFAULT`

The following examples show how to create remote models by specifying
`REMOTE WITH CONNECTION DEFAULT` in BigQuery.

### Example: Create a remote model over an Agent Platform model

The following SQL expression creates a [remote model](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model)
with a default connection:

```
CREATE OR REPLACE MODEL `mydataset.flash_model`
  REMOTE WITH CONNECTION DEFAULT
  OPTIONS(ENDPOINT = 'gemini-3.5-flash');
```

### Example: Create a remote model over a Cloud AI service

The following SQL expression creates a [remote model over a Cloud AI
service](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service)
with a default connection:

```
CREATE MODEL `project_id.mydataset.mymodel`
REMOTE WITH CONNECTION DEFAULT
 OPTIONS(REMOTE_SERVICE_TYPE = 'CLOUD_AI_VISION_V1')
```

### Example: Create a remote model with an HTTPS endpoint

The following SQL expression creates a [remote model with an HTTPS endpoint](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https)
and a default connection:

```
CREATE MODEL `project_id.mydataset.mymodel`
 INPUT(f1 INT64, f2 FLOAT64, f3 STRING, f4 ARRAY)
 OUTPUT(out1 INT64, out2 INT64)
 REMOTE WITH CONNECTION DEFAULT
 OPTIONS(ENDPOINT = 'https://us-central1-aiplatform.googleapis.com/v1/projects/myproject/locations/us-central1/endpoints/1234')
```

## What's next

- Learn about [default configuration](/bigquery/docs/default-configuration) in BigQuery.

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
