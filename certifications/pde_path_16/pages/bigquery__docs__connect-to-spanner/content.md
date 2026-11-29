# Connect to Spanner Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/connect-to-spanner

- On this page
- [Before you begin](#before_you_begin)
- [Create Spanner connections](#create-spanner-connection)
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
- [Create Spanner connections](#create-spanner-connection)
- [Share connections with users](#share_connections)
- [What's next](#whats_next)

# Connect to Spanner Stay organized with collections Save and categorize content based on your preferences.

A Spanner [connection](/bigquery/docs/connections-api-intro) in
BigQuery lets users [query data in
Spanner](/bigquery/docs/spanner-federated-queries) in real time
without copying or moving data into BigQuery. You can create a Spanner
connection and share it with users.

## Before you begin

- Enable the BigQuery Connection API.  

  [Enable the API](https://console.cloud.google.com/apis/library/bigqueryconnection.googleapis.com)
- To get the permissions that
  you need to connect to Spanner,
  ask your administrator to grant you the
  [BigQuery Connection Admin](/iam/docs/roles-permissions/bigquery#bigquery.connectionAdmin)  (`roles/bigquery.connectionAdmin`) IAM role on the project.
  For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

  You might also be able to get
  the required permissions through [custom
  roles](/iam/docs/creating-custom-roles) or other [predefined
  roles](/iam/docs/roles-overview#predefined).

## Create Spanner connections

Select one of the following options:

[Console](#console)  [bq](#bq)  [API](#api)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Data** pane, click add **Add data**.

   The **Add data** dialog opens.
3. In the **Filter By** pane, in the **Data Source Type** section, select **Databases**.

   Alternatively, in the **Search for data sources** field, you can enter
   `Spanner`.
4. In the **Featured data sources** section, click **Google Cloud Spanner**.
5. Click the **Google Cloud Spanner: BigQuery Federation** solution card.
6. In the **External data source** pane, enter the following information:

   - For **Connection type**, select **Cloud Spanner**.
   - For **Connection ID**, enter an identifier for the connection
     resource. Letters, numbers, and underscores are allowed.
   - For **Location type**, select a BigQuery
     location (or region) that is
     [compatible with your external data source region](/bigquery/docs/federated-queries-intro#supported_regions).
   - Optional: For **Friendly name**, enter a user-friendly name for the
     connection, such as `My connection resource`. The friendly name can
     be any value that helps you identify the connection resource if you
     need to modify it later.
   - Optional: For **Description**, enter a description for this
     connection resource.
   - For **Database name**, enter the name of the Spanner
     database in the following format:
     `"projects/PROJECT_ID/instances/INSTANCE/databases/DATABASE"`
   - Optional: To perform parallel reads, select **Read data in
     parallel**. Spanner can divide certain queries into
     smaller pieces, or partitions, and fetch the partitions in parallel.
     For more information, see [Read data in parallel](/spanner/docs/reads#read_data_in_parallel)
     in the Spanner documentation. This option is
     restricted to queries whose first operator in the execution plan is
     a [distributed union](/spanner/docs/query-execution-operators#distributed-union)
     operator. Other queries return an error. To view the query execution
     plan for a Spanner query, see [Understand how
     Spanner executes queries](/spanner/docs/sql-best-practices#how-execute-queries).
   - Optional: For **Database role**, enter the name of a
     Spanner database role. If not empty, this
     connection queries Spanner using this database role
     by default. Spanner fine-grained access control users who submit
     queries through this connection
     must have been granted access to this role by their administrator,
     and the database role must have the `SELECT` privilege on all schema
     objects specified in external queries. For information about
     fine-grained access control, see [About fine-grained access control](/spanner/docs/fgac-about).
   - Optional: To enable Data Boost, select **Use Spanner Data Boost**. [Data Boost](/bigquery/docs/spanner-federated-queries#data_boost)
     lets you execute analytics queries and data exports
     with near-zero impact to existing workloads on the provisioned
     BigQuery instance. To enable Data Boost, select **Data Boost** and **Read data in parallel.**
7. Click **Create connection**.

To create the connection, use the
[`bq mk`](/bigquery/docs/reference/bq-cli-reference#mk-connection) command
with the `--connection` flag.

```
bq mk --connection \
    --connection_type=CLOUD_SPANNER \
    --properties='PROPERTIES' \
    --location=LOCATION \
    --display_name='FRIENDLY_NAME' \
    --description 'DESCRIPTION' \
    CONNECTION_ID
```

Replace the following:

- `PROPERTIES`: a JSON object with the following
  fields:

  - `"database"`: the Spanner database for the connection

    Specify as a string with the following format:
    `"projects/PROJECT_ID/instances/INSTANCE/databases/DATABASE"`.
  - `"use_parallelism"`: (Optional) if `true`, this connection performs
    parallel reads

    The default value is `false`. Spanner can divide certain
    queries into smaller pieces, or partitions, and fetch the partitions in
    parallel. For more information, see [Read data in parallel](/spanner/docs/reads#read_data_in_parallel)
    in the Spanner documentation. This option is restricted
    to queries whose first operator in the execution plan is a [distributed
    union](/spanner/docs/query-execution-operators#distributed-union)
    operator. Other queries return an error. To view the query execution
    plan for a Spanner query, see [Understand how
    Spanner executes queries](/spanner/docs/sql-best-practices#how-execute-queries).
  - `"database_role"`: (Optional) If not empty, this connection queries
    Spanner using this database role by default.
    Spanner fine-grained access control users who submit
    queries through this connection
    must have been granted access to this role by their administrator,
    and the database role must have the `SELECT` privilege on all schema
    objects specified in external queries.

    If not specified, the connection authenticates with
    IAM predefined roles for Spanner, and
    the principal running queries with this connection must have
    been granted the `roles/spanner.databaseReader` IAM
    role.

    For information about
    fine-grained access control, see [About fine-grained access control](/spanner/docs/fgac-about).
  - `"useDataBoost"`: (Optional) If `true`, this connection lets users use [Data Boost](/bigquery/docs/spanner-federated-queries#data_boost). Data Boost lets users run federated queries in separate, independent, compute capacity distinct from provisioned instances to avoid impacting existing workloads. To enable Data Boost, set `"useDataBoost"` to `true` and `"use_parallelism"` to `true`.

    In order to use Data Boost, the principal running queries with this connection must have been granted the `spanner.databases.useDataBoost` permission. This permission is included by default in the `roles/spanner.admin` and `roles/spanner.databaseAdmin` roles.
- `LOCATION`: a BigQuery location that
  is [compatible with your external data source region](/bigquery/docs/federated-queries-intro#supported_regions).
- `CONNECTION_ID`: an identifier for the connection
  resource

  The connection ID can contain letters, numbers and underscores.
  If you don't provide a connection ID, BigQuery
  automatically generates a unique ID.

  The following example creates a new connection resource named
  `my_connection_id`.

  ```
  bq mk --connection \
    --connection_type='CLOUD_SPANNER' \
    --properties='{"database":"projects/my_project/instances/my_instance/databases/database1"}' \
    --project_id=federation-test \
    --location=us \
    my_connection_id
  ```

Call the [`CreateConnection` method](/bigquery/docs/reference/bigqueryconnection/rpc/google.cloud.bigquery.connection.v1#createconnectionrequest) within
the `ConnectionService` service.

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
- Learn about [federated queries](/bigquery/docs/federated-queries-intro).
- Learn how to [query Spanner data](/bigquery/docs/spanner-federated-queries).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
