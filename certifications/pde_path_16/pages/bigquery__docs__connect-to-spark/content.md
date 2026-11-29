# Connect to Apache Spark Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/connect-to-spark

- On this page
- [Before you begin](#before_you_begin)
  - [Location considerations](#location-considerations)
- [Create connections](#create-spark-connection)
- [Grant access to the service account](#grant-access)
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
  - [Location considerations](#location-considerations)
- [Create connections](#create-spark-connection)
- [Grant access to the service account](#grant-access)
- [Share connections with users](#share_connections)
- [What's next](#whats_next)

# Connect to Apache Spark Stay organized with collections Save and categorize content based on your preferences.

An Apache Spark [connection](/bigquery/docs/connections-api-intro) in
BigQuery lets users connect BigQuery to
Managed Service for Apache Spark so that you can [run stored procedures
for Apache Spark](/bigquery/docs/spark-procedures). You can create this connection, grant the
required permissions to its service account, and share the connection with
users.

## Before you begin

- Enable the BigQuery Connection API.

  [Enable the API](https://console.cloud.google.com/apis/library/bigqueryconnection.googleapis.com)
- To get the permissions that
  you need to create a Spark connection,
  ask your administrator to grant you the
  [BigQuery Connection Admin](/iam/docs/roles-permissions/bigquery#bigquery.connectionAdmin)  (`roles/bigquery.connectionAdmin`) IAM role on the project.
  For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

  You might also be able to get
  the required permissions through [custom
  roles](/iam/docs/creating-custom-roles) or other [predefined
  roles](/iam/docs/roles-overview#predefined).
- Optional: To manage your metadata using [Dataproc Metastore](/dataproc-metastore/docs/overview),
  ensure that you have [created a Dataproc Metastore service](/dataproc-metastore/docs/create-service).
- Optional: To [view job history using Spark History Server web
  interfaces](/dataproc/docs/concepts/jobs/history-server#spark_history_server_web_interface),
  ensure that you have [created a Managed Service for Apache Spark Persistent History
  Server (PHS)](/dataproc/docs/concepts/jobs/history-server#create_a_phs_cluster).

### Location considerations

When you choose a location for your data, consider the following:

#### Multi-regions

You must specify Google Cloud resources located in the same large
geographic area:

- A connection in the BigQuery US multi-region can
  reference a [Spark History Server](/dataproc/docs/concepts/jobs/history-server) 
  or a [Dataproc Metastore](/dataproc-metastore/docs/overview)
  in any single region in the US geographic area, such as `us-central1`,
  `us-east4`, or `us-west2`.
- A connection in the BigQuery EU multi-region can
  reference a Spark History Server or a Dataproc Metastore in [member
  states](https://europa.eu/european-union/about-eu/countries_en) of the
  European Union, such as `europe-north1` or `europe-west3`.

#### Single regions

A connection in a single region can only reference Google Cloud
resources in the same region. For example, a connection in the single
region `us-east4` can only reference a Spark History Server or a
Dataproc Metastore in `us-east4`.

## Create connections

Select one of the following options:

[Console](#console)[bq](#bq)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Data** pane, click add **Add data**.

   The **Add data** dialog opens.
3. In the **Filter By** pane, in the **Data Source Type** section, select **Business Applications**.

   Alternatively, in the **Search for data sources** field, you can enter
   `Spark`.
4. In the **Featured data sources** section, click **Apache Spark**.
5. Click the **Apache Spark: BigQuery Federation** solution card.
6. In the **External data source** pane, enter the following information:

   - In the **Connection type** list, select **Apache Spark**.
   - In the **Connection ID** field, enter a name for your connection—for
     example, `spark_connection`.
   - In the **Data location** list, select a region.

   You can create a connection in [regions and multi-regions that support
   BigQuery](/bigquery/docs/locations).
   For more information, see [Location considerations](#location-considerations).

   - Optional: From the **Metastore service** list, select a
     [Dataproc Metastore](/dataproc-metastore/docs/overview).
   - Optional: In the **History server cluster** field, enter a
     [Managed Service for Apache Spark Persistent History Server](/dataproc/docs/concepts/jobs/history-server#create_a_phs_cluster).
7. Click **Create connection**.
8. Click **Go to connection**.
9. In the **Connection info** pane, copy the service account ID for use in a
   following step.

1. In a command-line environment, use the [`bq mk`
   command](/bigquery/docs/reference/bq-cli-reference#bq_mk) to create a
   connection:

   ```
   bq mk --connection --connection_type='SPARK' \
    --properties=PROPERTIES \
    --project_id=PROJECT_ID \
    --location=LOCATION
    CONNECTION_ID
   ```

   Replace the following:

   - `PROPERTIES`: a key-value pair to provide
     connection-specific parameters in JSON format

     For example:

     ```
     --properties='{
     "metastoreServiceConfig": {"metastoreService": "METASTORE_SERVICE_NAME"},
     "sparkHistoryServerConfig": {"dataprocCluster": "MANAGED_SERVICE_FOR_APACHE_SPARK_CLUSTER_NAME"}
     }'
     ```

     Replace the following:

     - `METASTORE_SERVICE_NAME`: the
       [Dataproc Metastore with a gRPC
       network configuration](/dataproc-metastore/docs/endpoint-protocol#grpc_network_configuration)—for
       example, `projects/my-project-id/locations/us-central1/services/my-service`

       For more information, see how to access the [stored Hive metastore
       metadata using an endpoint protocol](/dataproc-metastore/docs/endpoint-protocol).
     - `MANAGED_SERVICE_FOR_APACHE_SPARK_CLUSTER_NAME`: the Spark History
       Server configuration—for example,
       `projects/my-project-id/regions/us-central1/clusters/my-cluster`

       For more information, see [Create a Persistent History Server
       cluster](/dataproc/docs/concepts/jobs/history-server#create_a_phs_cluster).
   - `PROJECT_ID`: your Google Cloud project ID
   - `LOCATION`: the location where you want to store
     the connection—for example, `US`
   - `CONNECTION_ID`: the connection
     ID—for example, `myconnection`

     When you [view the connection details](/bigquery/docs/working-with-connections#view-connections)
     in the Google Cloud console, the connection ID is the value in the last
     section of the fully qualified connection ID that is shown in
     **Connection ID**—for example `projects/.../locations/.../connections/myconnection`
2. Retrieve and copy the service account ID because you need it in another step:

   ```
   bq show --location=LOCATION --connection PROJECT_ID.LOCATION.CONNECTION_ID
   ```

   The output is similar to the following:

   ```
   Connection myproject.us.myconnection

          name           type                    properties
   ---------------------- ------- ---------------------------------------------------
   myproject.us.myconnection  SPARK   {"serviceAccountId": "bqserver@example.iam.gserviceaccount.com"}
   ```

For information about how to manage connections, see [Manage connections](/bigquery/docs/working-with-connections).

## Grant access to the service account

To let a stored procedure for Apache Spark access your Google Cloud
resources, you need to grant the service account that's
associated with the stored procedure's connection the necessary IAM
permissions. Alternatively, you can use your
[custom service account](/bigquery/docs/spark-procedures#use_a_custom_service_account)
for data access.

- To read and write data from and to BigQuery, you need to give
  the service account the following IAM permissions:

  - `bigquery.tables.*` on your BigQuery tables
  - `bigquery.readsessions.*` on your project

  The `roles/bigquery.admin` IAM role includes the permissions
  that the service account needs in order to read and write data from and to
  BigQuery.

  **Note:** If your stored procedure writes data to a temporary
  Cloud Storage bucket and then [loads the
  Cloud Storage data to BigQuery](/bigquery/docs/batch-loading-data),
  then you need to give the service account the `bigquery.jobs.create` permission on
  your project. For more information about IAM roles and
  permissions in BigQuery, see [Access control with
  IAM](/bigquery/access-control).
- To read and write data from and to Cloud Storage, you need to give
  the service account the `storage.objects.*` permission on your
  Cloud Storage objects.

  The `roles/storage.objectAdmin` IAM role includes the permissions
  that the service account needs in order to read and write data from and to Cloud Storage.
- If you specify Dataproc Metastore when you create a
  connection, then for BigQuery to retrieve details about the
  metastore configuration, you need to give the service account the
  `metastore.services.get` permission on your Dataproc Metastore.

  The predefined `roles/metastore.metadataViewer` role includes the permission
  that the service account needs in order to retrieve details about the
  metastore configuration.

  You also need to grant the service account the `roles/storage.objectAdmin`
  role on the Cloud Storage bucket so that your stored
  procedure can access the Hive warehouse directory of your
  Dataproc Metastore (`hive.metastore.warehouse.dir`).
  If your stored procedure performs operations on the metastore, you
  might need to give additional permissions. For more information about
  IAM roles and permissions in Dataproc Metastore,
  see [Dataproc Metastore predefined roles and permissions](/dataproc-metastore/docs/iam-roles).
- If you specify a Managed Service for Apache Spark Persistent History Server when you
  create a connection, then you need to grant the service account the
  following roles:

  - The `roles/dataproc.viewer` role on your Managed Service for Apache Spark
    Persistent History Server that contains the `dataproc.clusters.get`
    permission.
  - The `roles/storage.objectAdmin` role on the Cloud Storage bucket
    that you specify for the property `spark:spark.history.fs.logDirectory`
    when you create the Managed Service for Apache Spark Persistent History Server.

  For more information, see [Managed Service for Apache Spark Persistent History
  Server](/dataproc/docs/concepts/jobs/history-server#create_a_phs_cluster) and
  [Managed Service for Apache Spark roles and permissions](/dataproc/docs/concepts/iam/iam).

## Share connections with users

You can grant the following roles to let users query data and manage connections:

- `roles/bigquery.connectionUser`: enables users to use connections to connect
  with external data sources and run queries on them.
- `roles/bigquery.connectionAdmin`: enables users to manage connections.

For more information about IAM roles and permissions in
BigQuery, see [Predefined roles and permissions](/bigquery/access-control).

Select one of the following options:

[Console](#console)  [bq](#bq)  [API](#api)  [Java](#java)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)

   Connections are listed in your project, in a group called **Connections**.
2. In the left pane, click explore **Explorer**:

   If you don't see the left pane, click last\_page **Expand left pane** to open the pane.
3. Click your project, click **Connections**, and then select a connection.
4. In the **Details** pane, click **Share** to share a connection.
   Then do the following:

   1. In the **Connection permissions** dialog, share the
      connection with other principals by adding or editing
      principals.
   2. Click **Save**.

You cannot share a connection with the bq command-line tool.
To share a connection, use the Google Cloud console or
the BigQuery Connections API method to share a connection.

Use the
[`projects.locations.connections.setIAM` method](/bigquery/docs/reference/bigqueryconnection/rest/v1/projects.locations.connections#methods)
in the BigQuery Connections REST API reference section, and
supply an instance of the `policy` resource.

Before trying this sample, follow the Java setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Java API
reference documentation](/java/docs/reference/google-cloud-bigquery/latest/overview).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
import com.google.api.resourcenames.ResourceName;
import com.google.cloud.bigquery.connection.v1.ConnectionName;
import com.google.cloud.bigqueryconnection.v1.ConnectionServiceClient;
import com.google.iam.v1.Binding;
import com.google.iam.v1.Policy;
import com.google.iam.v1.SetIamPolicyRequest;
import java.io.IOException;

// Sample to share connections
public class ShareConnection {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String projectId = "MY_PROJECT_ID";
    String location = "MY_LOCATION";
    String connectionId = "MY_CONNECTION_ID";
    shareConnection(projectId, location, connectionId);
  }

  static void shareConnection(String projectId, String location, String connectionId)
      throws IOException {
    try (ConnectionServiceClient client = ConnectionServiceClient.create()) {
      ResourceName resource = ConnectionName.of(projectId, location, connectionId);
      Binding binding =
          Binding.newBuilder()
              .addMembers("group:example-analyst-group@google.com")
              .setRole("roles/bigquery.connectionUser")
              .build();
      Policy policy = Policy.newBuilder().addBindings(binding).build();
      SetIamPolicyRequest request =
          SetIamPolicyRequest.newBuilder()
              .setResource(resource.toString())
              .setPolicy(policy)
              .build();
      client.setIamPolicy(request);
      System.out.println("Connection shared successfully");
    }
  }
}
```

## What's next

- Learn about different [connection types](/bigquery/docs/connections-api-intro).
- Learn about [managing connections](/bigquery/docs/working-with-connections).
- Learn how to [create a stored procedure for Apache Spark](/bigquery/docs/spark-procedures).
- Learn how to [manage stored procedures](/bigquery/docs/routines).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
