# View and subscribe to listings and data exchanges Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/analytics-hub-view-subscribe-listings

- On this page
- [Required roles](#required_roles)
- [Discover listings](#discover-listings)
- [Discover data exchanges](#discover-data-exchanges)
- [Subscribe to listings](#subscribe-listings)
- [Subscribe to data exchanges](#subscribe-data-exchanges)
- [View linked datasets](#view-linked-datasets)
- [Query linked datasets](#query-linked-datasets)
- [Update linked datasets](#update-linked-datasets)
- [View table metadata](#view-table-metadata)
- [Unsubscribe from or delete linked datasets](#delete-linked-datasets)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Required roles](#required_roles)
- [Discover listings](#discover-listings)
- [Discover data exchanges](#discover-data-exchanges)
- [Subscribe to listings](#subscribe-listings)
- [Subscribe to data exchanges](#subscribe-data-exchanges)
- [View linked datasets](#view-linked-datasets)
- [Query linked datasets](#query-linked-datasets)
- [Update linked datasets](#update-linked-datasets)
- [View table metadata](#view-table-metadata)
- [Unsubscribe from or delete linked datasets](#delete-linked-datasets)
- [What's next](#whats_next)

# View and subscribe to listings and data exchanges Stay organized with collections Save and categorize content based on your preferences.

In BigQuery sharing (formerly Analytics Hub), you can discover and
subscribe to listings and data exchanges to query shared data directly in
BigQuery without replicating data or incurring storage costs.
Subscribing creates read-only linked datasets in your project that let you
analyze shared tables and views alongside your existing resources.

## Required roles

To get the permissions that
you need to use listings,
ask your administrator to grant you the
following IAM roles:

- Discover listings and data exchanges:
  [Analytics Hub Viewer](/iam/docs/roles-permissions/analyticshub#analyticshub.viewer)  (`roles/analyticshub.viewer`)
  on the subscriber project
- Subscribe to listings:
  - [BigQuery User](/iam/docs/roles-permissions/bigquery#bigquery.user)  (`roles/bigquery.user`)
    on the subscriber project
  - [Analytics Hub Subscriber](/iam/docs/roles-permissions/analyticshub#analyticshub.subscriber)  (`roles/analyticshub.subscriber`)
    on the publisher's listing, exchange, or project
- Subscribe to data exchanges:
  - [BigQuery User](/iam/docs/roles-permissions/bigquery#bigquery.user)  (`roles/bigquery.user`)
    on the subscriber project
  - [Analytics Hub Subscriber](/iam/docs/roles-permissions/analyticshub#analyticshub.subscriber)  (`roles/analyticshub.subscriber`)
    on the data clean room
  - [Analytics Hub Subscription Owner role](/iam/docs/roles-permissions/analyticshub#analyticshub.subscriptionOwner)  (`roles/analyticshub.subscriptionOwner`)
    on the destination project
- View and query linked datasets:
  [BigQuery Data Viewer](/iam/docs/roles-permissions/bigquery#bigquery.dataViewer)  (`roles/bigquery.dataViewer`)
  on the subscriber project
- View table metadata:
  [BigQuery Data Viewer](/iam/docs/roles-permissions/bigquery#bigquery.dataViewer)  (`roles/bigquery.dataViewer`)
  on the subscriber project
- Update linked datasets:
  [BigQuery Data Owner](/iam/docs/roles-permissions/bigquery#bigquery.dataOwner)  (`roles/bigquery.dataOwner`)
  on the subscriber project
- Delete linked datasets:
  [BigQuery Admin](/iam/docs/roles-permissions/bigquery#bigquery.admin)  (`roles/bigquery.admin`)
  on the subscriber project

For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

These predefined roles contain
the permissions required to use listings. To see the exact permissions that are
required, expand the **Required permissions** section:

#### Required permissions

The following permissions are required to use listings:

- Create new datasets:
  `bigquery.datasets.create`
  on the subscriber project
- Query datasets:
  `bigquery.jobs.create`
  on the subscriber project

You might also be able to get
these permissions
with [custom roles](/iam/docs/creating-custom-roles) or
other [predefined roles](/iam/docs/roles-overview#predefined).

## Discover listings

To discover public and private listings, follow these steps:

1. In the Google Cloud console, go to the **Sharing (Analytics Hub)** page.

   [Go to Sharing (Analytics Hub)](https://console.cloud.google.com/bigquery/analytics-hub)
2. Click **Search listings**. A dialog appears that contains listings that you
   can access.
3. To filter listings by name or description, enter the text in the
   **Search for listings** field.
4. In the **Filters** section, filter listings by using the following fields:

   - **Listings**: select whether you want to view private listings, public
     listings, or
     [listings](/bigquery/docs/analytics-hub-introduction#listings)
     within your organization.
   - **Categories**: select one or more categories.
   - **Location**: select a location. You can only search by the data
     exchange location. For more information, see
     [Supported regions](/bigquery/docs/analytics-hub-introduction#supported-regions).
   - **Provider**: select a data provider. Some data providers require you to
     request access to their commercial datasets. After you request access,
     the data provider contacts you to share their datasets.
5. Browse the filtered listings.

## Discover data exchanges

To discover data exchanges, follow these steps:

1. In the Google Cloud console, go to the **Sharing (Analytics Hub)** page.

   [Go to Sharing (Analytics Hub)](https://console.cloud.google.com/bigquery/analytics-hub)
2. Click **Search listings**. A dialog appears that contains listings and data
   exchanges that you can subscribe to.
3. To filter data exchanges by name or description, enter the text in the
   **Search for listings** field.
4. In the **Filters** section, filter data clean room exchanges by using the
   following fields:

   - **Listings**: select the **Clean rooms** checkbox to view shared clean
     rooms.
   - **Categories**: select one or more categories.
   - **Location**: select a location. You can only search by the data
     exchange location. For more information, see
     [Supported regions](/bigquery/docs/analytics-hub-introduction#supported-regions).
5. Browse the filtered data clean rooms.

## Subscribe to listings

Subscribing to a [listing](/bigquery/docs/analytics-hub-introduction#listings)
gives you read-only access to the data in the listing by creating a
[linked dataset](/bigquery/docs/analytics-hub-introduction#linked_datasets)
in your project.

**Caution:** Avoid placing data in a project that is within a
VPC Service Controls perimeter. If your project is within a perimeter, add the
appropriate
[ingress and egress rules](/bigquery/docs/analytics-hub-vpc-sc-rules#subscribe_to_a_listing).

To subscribe to a listing, follow these steps:

[Console](#console)  [API](#api)

1. To view a list of listings that you have access to, follow the steps in
   [Discover listings](#discover-listings).
2. In the listings list, click the listing that you want to subscribe to. A
   dialog with the listing details appears. The dialog indicates whether the
   provider enabled subscriber email logging and lists the regions where the
   listing is available.
3. If the listing requires approval or purchase (such as a commercial
   dataset), click **Request access** or **Purchase via Marketplace**.
   Otherwise, click **Subscribe** to open the **Create linked dataset**
   dialog.
4. If the Analytics Hub API isn't enabled in your project, click
   **Enable Analytics Hub API** in the message that appears.
5. In the **Create linked dataset** dialog, specify the following details:

   - **Project**: enter the name of the project where you want to add the
     dataset.
   - **Linked dataset name**: enter a name for the linked dataset.
   - **Primary region**: select the region where you want to create the
     linked dataset.

     **Note:** The primary region doesn't need to match the provider's primary
     region. You can colocate your linked dataset in the provider's region
     to minimize replication latency.
   - Optional: **Replica regions**: select the regions where you want to
     create linked dataset replicas. Colocating your linked dataset with other
     data minimizes egress and facilitates cross-dataset joins. To create
     replicas, you must have the `bigquery.datasets.update` permission on the
     linked dataset.**Note:** The system attempts to create linked dataset replicas, but if the
   `bigquery.datasets.update` permission is missing on the linked dataset,
   replicas aren't created.
6. To create the linked dataset, click **Save**.

To subscribe to a listing, call the
[`projects.locations.dataExchanges.listings.subscribe` method](/bigquery/docs/reference/analytics-hub/rest/v1/projects.locations.dataExchanges.listings/subscribe):

```
POST https://analyticshub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataExchanges/DATAEXCHANGE_ID/listings/LISTING_ID:subscribe
```

Replace the following:

- `PROJECT_ID`: the Google Cloud project ID of the
  project that contains the listing that you want to subscribe to.
- `LOCATION`: the location of the listing.
- `DATAEXCHANGE_ID`: the data exchange ID of the
  listing.
- `LISTING_ID`: the listing ID that you want to
  subscribe to.
- `SUBSCRIBER_PROJECT_ID`: the Google Cloud project
  ID of your subscriber project where you want to create the linked dataset.
- `LINKED_DATASET_ID`: the ID that you want to give to
  the linked dataset.
- `PRIMARY_REGION`: the primary geographic region
  where you want to create the linked dataset.

In the body of the request, specify the dataset where you want to create the
[linked dataset](/bigquery/docs/analytics-hub-introduction#linked_datasets):

```
{
"destinationDataset": {
  "datasetReference": {
    "projectId": "SUBSCRIBER_PROJECT_ID",
    "datasetId": "LINKED_DATASET_ID"
  },
  "location": "PRIMARY_REGION"
}
}
```

To create a subscription with linked dataset replicas in multiple regions,
specify the primary region in the `location` field. To specify secondary
replica regions, add the regions to the
`destinationDataset.replica_locations` field. Ensure that all specified
regions are regions where the listing is available.

**Note:** The system attempts to create linked dataset replicas, but if the
`bigquery.datasets.update` permission is missing on the linked dataset,
replicas aren't created.

If the request is successful, the response body contains the
[subscription object](/bigquery/docs/reference/analytics-hub/rest/Shared.Types/Subscription).

If you enable subscriber email logging for the data exchange or listing with
the `logLinkedDatasetQueryUserEmail` field, the subscription response contains
`log_linked_dataset_query_user_email: true`. The logged data is available in
the `job_principal_subject` field of the
[`INFORMATION_SCHEMA.SHARED_DATASET_USAGE` view](/bigquery/docs/information-schema-shared-dataset-usage).

If you enable stored procedure sharing
([Preview](/products#product-launch-stages)), the listing response
contains `stored_procedure_config: true`.

**Note:** To run shared stored procedures in a linked dataset, you must
[authorize shared stored procedures](/bigquery/docs/authorized-routines) to
access resources in your project.

## Subscribe to data exchanges

Subscribing to a
[data exchange](/bigquery/docs/analytics-hub-introduction#data_exchanges)
gives you read-only access to the data in the data exchange by creating a
[linked dataset](/bigquery/docs/analytics-hub-introduction#linked_datasets)
in your project.

To subscribe to a data clean room exchange, follow these steps:

[Console](#console)  [API](#api)

1. To view a list of data clean room exchanges that you have access to,
   follow the steps in
   [Discover data exchanges](#discover-data-exchanges).
2. In the data clean room list, click the data clean room exchange that you
   want to subscribe to. A dialog with the data clean room exchange details
   appears.
3. Click **Subscribe** to open the **Add data clean room to project** dialog.
4. If the Analytics Hub API isn't enabled in your project, click
   **Enable Analytics Hub API** in the message that appears.
5. In the **Add data clean room to project** dialog, specify the following
   details:

   - **Destination**: enter the name of the project where you want to add the
     dataset.
6. To create the linked dataset, click **Save**.

To subscribe to a data clean room exchange, call the
[`projects.locations.dataExchanges.subscribe` method](/bigquery/docs/reference/analytics-hub/rest/v1/projects.locations.dataExchanges/subscribe):

```
POST https://analyticshub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/dataExchanges/DATAEXCHANGE_ID:subscribe
```

Replace the following:

- `PROJECT_ID`: the Google Cloud project ID of the
  project that contains the data exchange that you want to subscribe to.
- `LOCATION`: the location of the data exchange.
- `DATAEXCHANGE_ID`: the data exchange ID.
- `SUBSCRIBER_PROJECT_ID`: the Google Cloud project
  ID of your subscriber project where you want to create the linked dataset.
- `SUBSCRIPTION_ID`: the name of the subscription to
  create.
- `LINKED_DATASET_ID`: the ID that you want to give to
  the linked dataset.
- `PRIMARY_REGION`: the primary geographic region
  where you want to create the linked dataset.

In the body of the request, specify the destination location, subscription
name, and the dataset where you want to create the
[linked dataset](/bigquery/docs/analytics-hub-introduction#linked_datasets):

```
{
"destination": "projects/SUBSCRIBER_PROJECT_ID/locations/LOCATION",
"subscription": "SUBSCRIPTION_ID",
"destinationDataset": {
  "datasetReference": {
    "projectId": "SUBSCRIBER_PROJECT_ID",
    "datasetId": "LINKED_DATASET_ID"
  },
  "location": "PRIMARY_REGION"
}
}
```

If the request is successful, the response body contains the
[operation object](/bigquery/docs/reference/analytics-hub/rest/v1/Operation).
If you have enabled subscriber email logging for the data exchange, the
subscription response contains `log_linked_dataset_query_user_email: true`.

## View linked datasets

Linked datasets are displayed together with other datasets in the
Google Cloud console.

To view linked datasets in your project, follow these steps:

[Console](#console)  [Cloud Shell](#cloud-shell)

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the left pane, click
   database
   **Data Explorer**:

   If you don't see the left pane, click
   last\_page **Expand left pane** to open
   the pane.
3. In the **Data** pane, click the project name that contains the
   linked dataset.

Alternatively, you can search for and view linked datasets with
[Knowledge Catalog](/knowledge-catalog/docs/search-assets).
To match all the BigQuery sharing linked datasets in your search query,
use the `type=dataset.linked` predicate. For more information, see
[Knowledge Catalog search syntax](/knowledge-catalog/docs/search-syntax).

To list linked datasets in your project using the `bq` command-line tool, run
the following command in Cloud Shell:

```
PROJECT=PROJECT_ID \
for dataset in $(bq ls --project_id $PROJECT | tail +3); do [ "$(bq show -d --project_id $PROJECT $dataset | egrep LINKED)" ] && echo $dataset; done
```

Replace `PROJECT_ID` with your Google Cloud project
ID.

**Note:** If a publisher
[removes a subscription](/bigquery/docs/analytics-hub-manage-listings#remove_a_subscription),
the linked dataset details page indicates that the dataset is unlinked.
Because you can't query an unlinked dataset, you can
[delete the unlinked dataset](#delete-linked-datasets).

## Query linked datasets

You can query tables and views in your linked datasets in the same way that you
[query any other BigQuery table](/bigquery/docs/managing-table-data#querying_table_data).

To query a table in a linked dataset, run a `SELECT` query that references your
project ID, the linked dataset ID, and the table name:

```
SELECT * FROM `PROJECT_ID`.`LINKED_DATASET_ID`.`TABLE_NAME`
LIMIT 10;
```

Replace the following:

- `PROJECT_ID`: your Google Cloud project ID.
- `LINKED_DATASET_ID`: the ID of the linked dataset.
- `TABLE_NAME`: the name of the table or view that you
  want to query.

For more information, see
[Run interactive queries](/bigquery/docs/running-queries).

## Update linked datasets

Resources in a linked dataset are *read-only*. You can't edit data or
metadata for resources in linked datasets, or specify permissions for individual
resources.

You can only update the description and labels of your linked datasets.
Changes to a linked dataset don't affect the source or shared datasets.

To update the description and labels of a linked dataset, follow these steps:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Explorer** pane, click explore
   **Explorer**:
3. In the **Explorer** pane, expand your project name, click **Datasets**, and
   click the linked dataset name to open it.
4. In the details pane, click
   mode\_edit **Edit details** and configure
   the following options:

   1. To add labels, see
      [Adding a label to a dataset](/bigquery/docs/adding-labels#adding_a_label_to_a_dataset).
   2. To enable
      [collation](/bigquery/docs/reference/standard-sql/collation-concepts),
      expand **Advanced options** and follow these steps:

      1. Select **Enable default collation**.
      2. In the **Default collation** list, select an option.
5. To save your changes, click **Save**.

## View table metadata

To view table metadata for a linked dataset, query the
[`INFORMATION_SCHEMA.TABLES`](/bigquery/docs/information-schema-tables)
view:

```
SELECT * FROM `LINKED_DATASET_ID`.INFORMATION_SCHEMA.TABLES;
```

Replace `LINKED_DATASET_ID` with the ID of your linked
dataset.

**Note:** [Region-based `INFORMATION_SCHEMA` queries](/bigquery/docs/information-schema-intro#region_qualifier)
don't return metadata for linked tables. For more information about unsupported
views, see [Limitations](/bigquery/docs/analytics-hub-introduction#limitations).

## Unsubscribe from or delete linked datasets

To unsubscribe from a dataset, delete the linked dataset. Deleting a
linked dataset doesn't delete the source dataset.

You can't retrieve a linked dataset after you delete it. However, you can
recreate the deleted linked dataset at any time by
[subscribing to the listing](#subscribe-listings) again.

If a publisher
[removes your subscription](/bigquery/docs/analytics-hub-manage-listings#remove_a_subscription),
your
[linked dataset](/bigquery/docs/analytics-hub-introduction#linked_datasets)
unlinks from the
[shared dataset](/bigquery/docs/analytics-hub-introduction#shared_datasets).
Because this is a publisher-initiated action on a subscriber-owned resource, the
linked dataset remains in your project in an unlinked state. You can remove the
unlinked dataset by deleting it.

To delete a linked dataset, follow these steps:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Explorer** pane, click explore
   **Explorer**:
3. In the **Explorer** pane, expand your project name, click **Datasets**, and
   click the linked dataset name to open it.
4. Click **Delete**.
5. In the **Delete linked dataset?** dialog, confirm deletion by entering
   `delete`.
6. Click **Delete**.

## What's next

- Learn about
  [BigQuery sharing](/bigquery/docs/analytics-hub-introduction).
- Learn how to
  [manage listings](/bigquery/docs/analytics-hub-manage-listings).
- Learn how to
  [manage data exchanges](/bigquery/docs/analytics-hub-manage-exchanges).
- Learn how to
  [view BigQuery sharing audit logs](/bigquery/docs/analytics-hub-audit-logging).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
