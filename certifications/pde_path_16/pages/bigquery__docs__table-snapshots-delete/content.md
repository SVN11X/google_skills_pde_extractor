# Delete table snapshots Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/table-snapshots-delete

- On this page
- [Permissions and roles](#permissions_and_roles)
  - [Permissions](#permissions)
  - [Roles](#roles)
- [Delete a table snapshot](#delete_a_table_snapshot)
- [Restore a deleted or expired table snapshot](#restore_a_deleted_or_expired_table_snapshot)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Permissions and roles](#permissions_and_roles)
  - [Permissions](#permissions)
  - [Roles](#roles)
- [Delete a table snapshot](#delete_a_table_snapshot)
- [Restore a deleted or expired table snapshot](#restore_a_deleted_or_expired_table_snapshot)
- [What's next](#whats_next)

# Delete table snapshots Stay organized with collections Save and categorize content based on your preferences.

This document describes how to delete a table snapshot by using the
Google Cloud console, a
[`DROP SNAPSHOT TABLE`](/bigquery/docs/reference/standard-sql/data-definition-language#drop_snapshot_table_statement)
GoogleSQL statement, a
[`bq rm`](/bigquery/docs/reference/bq-cli-reference#bq_rm) command,
or a BigQuery API
[`tables.delete`](/bigquery/docs/reference/rest/v2/tables/delete) call.
It also provides information about how to recover a table snapshot that was
deleted or that expired in the past seven days.
It is intended for users who are familiar with
[table snapshots](/bigquery/docs/table-snapshots-intro).

## Permissions and roles

This section describes the
[Identity and Access Management (IAM) permission](/bigquery/docs/access-control#bq-permissions)
that you need to delete a table snapshot, and the
[predefined IAM roles](/bigquery/docs/access-control#bigquery)
that grant those permissions.

### Permissions

To delete a table snapshot, you need the following permission:

| **Permission** | **Resource** |
| --- | --- |
| `bigquery.tables.deleteSnapshot` | The table snapshot that you want to delete |

### Roles

The predefined BigQuery roles that provide the required
permissions are as follows:

| **Role** | **Resource** |
| --- | --- |
| Any of the following:   `bigquery.dataOwner`  `bigquery.admin` | The table snapshot that you want to delete. |

## Delete a table snapshot

Delete a table snapshot as you would delete a standard table. You don't need to
delete a table snapshot that has expired.

You can delete a table snapshot by using one of the following options:

[Console](#console)  [SQL](#sql)  [bq](#bq)  [API](#api)

1. In the Google Cloud console, go to the **BigQuery** page.

[Go to BigQuery](https://console.cloud.google.com/bigquery)

1. In the left pane, click explore **Explorer**:

   If you don't see the left pane, click last\_page **Expand left pane** to open the pane.
2. In the **Explorer** pane, expand your project, click **Datasets**, and
   then click the dataset that has the table snapshot.
3. Click **Overview > Tables**, and then click the name of the
   table snapshot.
4. In the details pane, click **More > Delete**.
5. In the dialog that appears, type `delete`, and then click **Delete** again.

Use the
[`DROP SNAPSHOT TABLE` DDL statement](/bigquery/docs/reference/standard-sql/data-definition-language#drop_snapshot_table_statement):

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, enter the following statement:

   ```
   DROP SNAPSHOT TABLE PROJECT_ID.DATASET_NAME.SNAPSHOT_NAME;
   ```

   Replace the following:

   - `PROJECT_ID`: the project ID of the
     project that contains the snapshot.
   - `DATASET_NAME`: the name of the dataset
     that contains the snapshot.
   - `SNAPSHOT_NAME`: the name of the snapshot.
3. Click play\_circle **Run**.

For more information about how to run queries, see [Run an interactive query](/bigquery/docs/running-queries#queries).

Enter the following command in the Cloud Shell:

[Go to Cloud Shell](https://console.cloud.google.com/bigquery?cloudshell=true)

```
bq rm \
PROJECT_ID:DATASET_NAME.SNAPSHOT_NAME
```

Replace the following:

- `PROJECT_ID`: the project ID of the
  project that contains the snapshot.
- `DATASET_NAME`: the name of the dataset
  that contains the snapshot.
- `SNAPSHOT_NAME`: the name of the snapshot.

Call the
[`tables.delete`](/bigquery/docs/reference/rest/v2/tables/delete)
method with the following parameters:

| **Parameter** | **Value** |
| --- | --- |
| `projectId` | The project ID of the project that contains the snapshot. |
| `datasetId` | The name of the dataset that contains the snapshot. |
| `tableId` | The name of the snapshot. |

## Restore a deleted or expired table snapshot

You can recover a table snapshot that was deleted or that expired in
the past seven days in the same way that you recover a standard table. For more
information, see
[Restore table snapshots](/bigquery/docs/table-snapshots-restore).

## What's next

- [Create monthly snapshots of a table by using a service account that runs a scheduled query](/bigquery/docs/table-snapshots-scheduled).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-30 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-30 UTC."],[],[]]
