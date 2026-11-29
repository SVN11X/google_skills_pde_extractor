# Connect to AlloyDB for PostgreSQL Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/connect-to-alloydb

- On this page
- [Before you begin](#before_you_begin)
- [Create an AlloyDB connection](#create-alloydb-connection)
- [Grant access to the service account](#access-alloydb)
- [Share connections with users](#share_connections)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Before you begin](#before_you_begin)
- [Create an AlloyDB connection](#create-alloydb-connection)
- [Grant access to the service account](#access-alloydb)
- [Share connections with users](#share_connections)
- [What's next](#whats_next)

# Connect to AlloyDB for PostgreSQL Stay organized with collections Save and categorize content based on your preferences.

An AlloyDB for PostgreSQL [connection](/bigquery/docs/connections-api-intro) in
BigQuery lets users [query data in
AlloyDB](/bigquery/docs/alloydb-federated-queries) in real time
without copying or moving data into BigQuery. You can set up this connection by
[creating an AlloyDB connection](#create-alloydb-connection) and
[granting access to the service account](#access-alloydb).

## Before you begin

1. Enable the BigQuery Connection API.  

   [Enable the API](https://console.cloud.google.com/apis/library/bigqueryconnection.googleapis.com)
2. To get the permissions that
   you need to create an AlloyDB connection,
   ask your administrator to grant you the
   [BigQuery Connection Admin](/iam/docs/roles-permissions/bigquery#bigquery.connectionAdmin)  (`roles/bigquery.connectionAdmin`) IAM role on the project.
   For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

   You might also be able to get
   the required permissions through [custom
   roles](/iam/docs/creating-custom-roles) or other [predefined
   roles](/iam/docs/roles-overview#predefined).

## Create an AlloyDB connection

As a best practice, use connections to handle database credentials when you are
connecting to AlloyDB. Connections are encrypted and stored securely in the
BigQuery connection service. If the user credentials are valid
for other data in the source, you can reuse the connection. For example, you
can use one connection to query the same database in an AlloyDB instance multiple times.

Select one of the following options to create an AlloyDB connection:

[Console](#console)  [bq](#bq)  [API](#api)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Data** pane, click add **Add data**.

   The **Add data** dialog opens.
3. In the **Filter By** pane, in the **Data Source Type** section, select **Databases**.

   Alternatively, in the **Search for data sources** field, you can enter
   `alloydb`.
4. In the **Featured data sources** section, click **Google Cloud AlloyDB**.
5. Click the **AlloyDB: BigQuery Federation** solution card.
6. In the **External data source** dialog, enter the following information:

   - For **Connection type**, select **AlloyDB**.
   - For **Connection ID**, enter an identifier for the connection
     resource. Letters, numbers, and underscores are allowed. For example,
     `bq_alloydb_connection`.
   - For **Data location**, select a BigQuery
     location (or region) that is
     [compatible with your external data source region](/bigquery/docs/federated-queries-intro#supported_regions).
   - Optional: For **Friendly name**, enter a user-friendly name for
     the connection, such as `My connection resource`. The friendly name
     can be any value that helps you identify the connection
     resource if you need to modify it later.
   - Optional: For **Description**, enter a description for this
     connection resource.
   - Optional: **Encryption** If you want to use a [customer-managed encryption key (CMEK)](/bigquery/docs/customer-managed-encryption) to encrypt your credentials, select **Customer-managed encryption key (CMEK)** and then select a customer-managed key. Otherwise, your credentials are protected by the default Google-owned and Google-managed encryption key.
   - For **Database name**, enter the name of the database.
   - For **Database username**, enter the username for the database.
   - For **Database password**, enter the password for the database.
     - Optional: To see the password, click 
       visibility\_off  **Show password**.
   - For **AlloyDB Instance**, enter the connection URI of the AlloyDB
     primary or read instance with the **//alloydb.googleapis.com** prefix.

     - Sample URI: `//alloydb.googleapis.com/projects/PROJECT_ID/locations/REGION_ID/clusters/CLUSTER_NAME/instances/INSTANCE_ID`**Note:** If the same user credentials are valid for other databases in
     the external data source, that user can query those databases
     through the same connection resource.
7. Click **Create connection**.
8. Click **Go to connection**.
9. In the **Connection info** pane, copy the service account ID for use in the
   [next step](/bigquery/docs/connect-to-alloydb#access-alloydb) to grant
   the correct IAM permissions.

Enter the [`bq mk`](/bigquery/docs/reference/bq-cli-reference#bq_mk) command
with the following flags:

```
  bq mk \
  --connection \
  --location=LOCATION \
  --project_id=PROJECT_ID \
  --connector_configuration '{
    "connector_id": "google-alloydb",
    "asset": {
      "database": "DATABASE",
      "google_cloud_resource": "RESOURCE_PATH"
    },
    "authentication": {
      "username_password": {
        "username": "USERNAME",
        "password": {
          "plaintext": "PASSWORD"
        }
      }
    }
  }' \
  CONNECTION_ID
```

Replace the following:

- `LOCATION`: Specify a region of the BigQuery
  dataset to be combined with the data from AlloyDB. Queries that use
  this connection must be run from this region.
- `PROJECT_ID`: Enter your Google Cloud project ID.
- `DATABASE`: Enter the database name.
- `RESOURCE_PATH`: Enter the connection URI of the AlloyDB primary or read instance with the **//alloydb.googleapis.com** prefix.
  - Sample URI: `//alloydb.googleapis.com/projects/PROJECT_ID/locations/REGION_ID/clusters/CLUSTER_NAME/instances/INSTANCE_ID`
- `USERNAME`: Enter the database user's name.
- `PASSWORD`: Enter the database user's password.
- `CONNECTION_ID`: Enter a connection ID to identify this
  connection.

Optional flag:

- `--kms_key_name`: A customer-managed encryption key. If omitted, credentials are protected by the default Google-owned and Google-managed encryption key.

Within the BigQuery Connection API, you can invoke `CreateConnection` within
the `ConnectionService` to instantiate a connection. See the [client library page](/bigquery/docs/reference/bigqueryconnection) for more details.

## Grant access to the service account

A [service account](/iam/docs/service-agents) is automatically created when you
create the first connection within a project. The service account's name is
**BigQuery Connection Service Agent**. To get the service account ID, [view your
connection details](/bigquery/docs/working-with-connections#view-connections).
The service account ID is of the following format:

`service-PROJECT_NUMBER@gcp-sa-bigqueryconnection.iam.gserviceaccount.com`.

**Note:** The service account used by a connection is a Google-managed service
agent. By design, this service account is not visible on the **IAM & Admin**
page by default. To view Google-provided role grants on the **IAM & Admin**
page, select the **Include Google-provided role grants** checkbox.

To connect to AlloyDB, you must give the new connection access to
AlloyDB so that BigQuery can access data on behalf
of users. The service account must have the following permission:

- `alloydb.instances.connect`

You can grant the service account associated with the connection the
[AlloyDB Client IAM role](/alloydb/docs/reference/iam-roles-permissions#roles),
which already has this permission assigned. You can omit this step if the
service account already has the required permission.

[Console](#console)  [gcloud](#gcloud)

1. Go to the **IAM & Admin** page.

   [Go to IAM & Admin](https://console.cloud.google.com/project/_/iam-admin)
2. Click person\_add **Grant Access**.

   The **Add principals** dialog opens.
3. In the **New principals** field, enter the service account ID taken from
   the [connection information](/bigquery/docs/working-with-connections#view-connections).
4. In the **Assign roles** section, select **AlloyDB Client**
   (`roles/alloydb.client`).
5. Click **Save**.

Use the
[`gcloud projects add-iam-policy-binding`](/iam/docs/granting-changing-revoking-access#grant-single-role)
command:

```
gcloud projects add-iam-policy-binding PROJECT_ID --member=serviceAccount:SERVICE_ACCOUNT_ID --role=roles/alloydb.client
```

Provide the following values:

- `PROJECT_ID`: Your Google Cloud project ID.
- `SERVICE_ACCOUNT_ID`: The service account ID taken
  from the [connection information](/bigquery/docs/working-with-connections#view-connections).

**Note:** For more information on how to grant and revoke IAM roles,
see [Manage access to projects, folders, and
organizations](/iam/docs/granting-changing-revoking-access#view-access).

## Share connections with users

You can grant the following roles to let users query data and manage connections:

- `roles/bigquery.connectionUser`: enables users to use connections to connect
  with external data sources and run queries on them.
- `roles/bigquery.connectionAdmin`: enables users to manage connections.

For more information about IAM roles and permissions in
BigQuery, see [Predefined roles and permissions](/bigquery/access-control).

Select one of the following options:

[Console](#console)  [bq](#bq)  [API](#api)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)

   Connections are listed in your project,
   in a group called **Connections**.
2. In the left pane, click explore **Explorer**:

   If you don't see the left pane, click last\_page **Expand left pane** to open the pane.
3. In the **Explorer** pane, expand your project name.
4. Click **Connections** and then click the connection.
5. In the **Details** pane, click **Share** to share a connection.
   Then do the following:

   1. In the **Connection permissions** dialog, share the
      connection with other principals by adding or editing
      principals.
   2. Click **Save**.

Use the following [`set-iam-policy` command](/bigquery/docs/reference/bq-cli-reference#bq_set-iam-policy):

```
  bq set-iam-policy RESOURCE FILE_NAME
```

Replace the following:

- `RESOURCE`: Enter the resource name in the `project_id.region.connection_id` or `region.connection_id` format.
- `FILE_NAME`: Enter the filename that contains the
  IAM policy in a JSON format.

For more information about the set-iam-policy command, see [Control access to resources with IAM](/bigquery/docs/control-access-to-resources-iam#bq).

Use the
[`projects.locations.connections.setIAM` method](/bigquery/docs/reference/bigqueryconnection/rest/v1/projects.locations.connections#methods)
in the BigQuery Connections REST API reference section and
supply an instance of the `policy` resource.

## What's next

- Learn about different [connection types](/bigquery/docs/connections-api-intro).
- Learn about [managing connections](/bigquery/docs/working-with-connections).
- Learn about [federated queries](/bigquery/docs/federated-queries-intro).
- Learn how to [query AlloyDB data](/bigquery/docs/alloydb-federated-queries).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
