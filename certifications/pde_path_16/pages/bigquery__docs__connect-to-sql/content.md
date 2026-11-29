# Connect to Cloud SQL Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/connect-to-sql

- On this page
- [Before you begin](#before_you_begin)
- [Create Cloud SQL connections](#create-sql-connection)
- [Grant access to the service agent](#access-sql)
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
- [Create Cloud SQL connections](#create-sql-connection)
- [Grant access to the service agent](#access-sql)
- [Share connections with users](#share_connections)
- [What's next](#whats_next)

# Connect to Cloud SQL Stay organized with collections Save and categorize content based on your preferences.

A Cloud SQL [connection](/bigquery/docs/connections-api-intro) in
BigQuery lets users [query data in
Cloud SQL](/bigquery/docs/cloud-sql-federated-queries) in real time
without copying or moving data into BigQuery. You can set up this connection by
[creating a Cloud SQL connection](#create-sql-connection) and [granting
access to the BigQuery Connection Service Agent](#access-sql).

## Before you begin

1. Select the project that contains the Cloud SQL database.  

   [Go to project selector](https://console.cloud.google.com/projectselector2/home/dashboard)
2. Enable the BigQuery Connection API.  

   [Enable the API](https://console.cloud.google.com/apis/library/bigqueryconnection.googleapis.com)
3. Ensure that the Cloud SQL instance has a
   [public IP connection](/sql/docs/mysql/configure-ip) or a [private connection](/sql/docs/mysql/configure-private-ip):  
   - To secure your Cloud SQL instances, you can add public IP connectivity
     without an authorized address. This makes the instance inaccessible from
     the public internet but accessible to queries from BigQuery.
   - To let BigQuery access Cloud SQL data over a
     private connection, configure private IP connectivity for a
     [new](/sql/docs/mysql/configure-private-ip#new-private-instance)
     or an [existing](/sql/docs/mysql/configure-private-ip#existing-private-instance)
     Cloud SQL instance, and then select the **Enable private path**
     checkbox. This service uses an internal direct path instead of the private IP
     address inside of the Virtual Private Cloud.
4. To get the permissions that
   you need to create a Cloud SQL connection,
   ask your administrator to grant you the
   [BigQuery Connection Admin](/iam/docs/roles-permissions/bigquery#bigquery.connectionAdmin)  (`roles/bigquery.connectionAdmin`) IAM role on the project.
   For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

   You might also be able to get
   the required permissions through [custom
   roles](/iam/docs/creating-custom-roles) or other [predefined
   roles](/iam/docs/roles-overview#predefined).

## Create Cloud SQL connections

As a best practice, use connections to handle database credentials when you are
connecting to Cloud SQL. Connections are encrypted and stored securely in the
BigQuery connection service. If the user credentials are valid
for other data in the source, you can re-use the connection. For example, you
might be able to use one connection to query multiple databases residing in the
same Cloud SQL instance.

Select one of the following options to create a Cloud SQL connection:

[Console](#console)  [bq](#bq)  [API](#api)  [Java](#java)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Data** pane, click add **Add data**.

   The **Add data** dialog opens.
3. In the **Filter By** pane, in the **Data Source Type** section, select **Databases**.

   Alternatively, in the **Search for data sources** field, you can enter
   `mysql`.
4. In the **Featured data sources** section, click **MySQL**.
5. Click the **CloudSQL (MySQL): BigQuery Federation** solution card.
6. In the **External data source** dialog, enter the following information:

   - For **Connection type**, select the type of source, for example **MySQL** or **PostgreSQL**.
   - For **Connection ID**, enter an identifier for the connection
     resource. Letters, numbers, and underscores are allowed. For example,
     `bq_sql_connection`.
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
   - If you chose Cloud SQL MySQL or Postgres for the connection type,
     for **Cloud SQL connection name**, enter the full
     [name of the Cloud SQL instance](/sql/docs/mysql/instance-settings#instance-id-2ndgen),
     usually in the format `project-id:location-id:instance-id`.
     You can find the instance ID on the detail page of the
     [Cloud SQL instance](https://console.cloud.google.com/sql/instances)
     you want to query.
   - For **Database name**, enter the name of the database.
   - For **Database username**, enter the username for the database.
   - For **Database password**, enter the password for the database.

     - Optional: To see the password, click 
       visibility\_off  **Show password**.**Note:** If the same user credentials are valid for other databases in
     the external data source, that user can query those databases
     through the same connection resource.
7. Click **Create connection**.
8. Click **Go to connection**.
9. In the **Connection info** pane, copy the service account ID for use in a
   following step.

Enter the `bq mk` command and supply the connection flag:
`--connection`. The following flags are also required:

- `--connection_type`
- `--properties`
- `--connection_credential`
- `--project_id`
- `--location`

The following flags are optional:

- `--display_name`: The friendly name for the connection.
- `--description`: A description of the connection.
- `--kms_key_name`: A customer-managed encryption key. If omitted, credentials are protected by the default Google-owned and Google-managed encryption key.

The `connection_id` is an optional parameter that can be added as the last argument of the command which
is used for storage internally. If a connection ID is not provided a unique ID is automatically generated.
The `connection_id` can contain letters, numbers, and underscores.

```
    bq mk --connection --display_name='friendly name' --connection_type=TYPE \
      --properties=PROPERTIES --connection_credential=CREDENTIALS \
      --project_id=PROJECT_ID --location=LOCATION \
      CONNECTION_ID
```

Replace the following:

- `TYPE`: the type of the external data source.
- `PROPERTIES`: the parameters for the created
  connection in JSON format. For example:
  `--properties='{"param":"param_value"}'`. For
  creating a connection resource, you must supply the `instanceID`,
  `database`, and `type` parameters.
- `CREDENTIALS`: the parameters `username` and
  `password`.
- `PROJECT_ID`: your project ID.
- `LOCATION`: the region your Cloud SQL instance
  is located in, or the corresponding multi-region.
- `CONNECTION_ID`: the connection identifier.

For example, the following command creates a new connection resource
named my\_new\_connection (friendly name: "My new connection") in a project
with the ID `federation-test`.

```
bq mk --connection --display_name='friendly name' --connection_type='CLOUD_SQL' \
  --properties='{"instanceId":"federation-test:us-central1:mytestsql","database":"mydatabase","type":"MYSQL"}' \
  --connection_credential='{"username":"myusername", "password":"mypassword"}' \
  --project_id=federation-test --location=us my_connection_id
```

Within the BigQuery Connection API, you can invoke `CreateConnection` within
the `ConnectionService` to instantiate a connection. See the [client library page](/bigquery/docs/reference/bigqueryconnection) for more details.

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
import com.google.cloud.bigquery.connection.v1.CloudSqlCredential;
import com.google.cloud.bigquery.connection.v1.CloudSqlProperties;
import com.google.cloud.bigquery.connection.v1.Connection;
import com.google.cloud.bigquery.connection.v1.CreateConnectionRequest;
import com.google.cloud.bigquery.connection.v1.LocationName;
import com.google.cloud.bigqueryconnection.v1.ConnectionServiceClient;
import java.io.IOException;

// Sample to create a connection with cloud MySql database
public class CreateConnection {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String projectId = "MY_PROJECT_ID";
    String location = "MY_LOCATION";
    String connectionId = "MY_CONNECTION_ID";
    String database = "MY_DATABASE";
    String instance = "MY_INSTANCE";
    String instanceLocation = "MY_INSTANCE_LOCATION";
    String username = "MY_USERNAME";
    String password = "MY_PASSWORD";
    String instanceId = String.format("%s:%s:%s", projectId, instanceLocation, instance);
    CloudSqlCredential cloudSqlCredential =
        CloudSqlCredential.newBuilder().setUsername(username).setPassword(password).build();
    CloudSqlProperties cloudSqlProperties =
        CloudSqlProperties.newBuilder()
            .setType(CloudSqlProperties.DatabaseType.MYSQL)
            .setDatabase(database)
            .setInstanceId(instanceId)
            .setCredential(cloudSqlCredential)
            .build();
    Connection connection = Connection.newBuilder().setCloudSql(cloudSqlProperties).build();
    createConnection(projectId, location, connectionId, connection);
  }

  static void createConnection(
      String projectId, String location, String connectionId, Connection connection)
      throws IOException {
    try (ConnectionServiceClient client = ConnectionServiceClient.create()) {
      LocationName parent = LocationName.of(projectId, location);
      CreateConnectionRequest request =
          CreateConnectionRequest.newBuilder()
              .setParent(parent.toString())
              .setConnection(connection)
              .setConnectionId(connectionId)
              .build();
      Connection response = client.createConnection(request);
      System.out.println("Connection created successfully :" + response.getName());
    }
  }
}
```

## Grant access to the service agent

A [service agent](/iam/docs/service-agents) is automatically created when you
create the first connection to Cloud SQL within the project.
The service agent's name is **BigQuery Connection Service
Agent**. To get the service agent ID, [view your connection details](/bigquery/docs/working-with-connections#view-connections). The service agent ID is of the
following format:

`service-PROJECT_NUMBER@gcp-sa-bigqueryconnection.iam.gserviceaccount.com`.

To connect to Cloud SQL, you must give the new connection read-only
access to Cloud SQL so that BigQuery can access files on
behalf of users. The service agent must have the following permissions:

- `cloudsql.instances.connect`
- `cloudsql.instances.get`

You can grant the service agent associated with the connection the
[Cloud SQL Client IAM role](/sql/docs/mysql/iam-roles#roles)
(`roles/cloudsql.client`), which has these permissions assigned.
You can skip the following steps if the service agent already has the required
permissions.

[Console](#console)  [gcloud](#gcloud)

1. Go to the **IAM & Admin** page.

   [Go to IAM & Admin](https://console.cloud.google.com/project/_/iam-admin)
2. Click person\_add **Grant Access**.

   The **Add principals** dialog opens.
3. In the **New principals** field, enter the service agent name
   **BigQuery Connection Service Agent** or the service agent ID taken from
   the [connection information](/bigquery/docs/working-with-connections#view-connections).
4. In the **Select a role** field, select **Cloud SQL**, and then select
   **Cloud SQL Client**.
5. Click **Save**.

Use the
[`gcloud projects add-iam-policy-binding`](/iam/docs/granting-changing-revoking-access#grant-single-role)
command:

```
gcloud projects add-iam-policy-binding PROJECT_ID --member=serviceAccount:SERVICE_AGENT_ID --role=roles/cloudsql.client
```

Provide the following values:

- `PROJECT_ID`: Your Google Cloud project ID.
- `SERVICE_AGENT_ID`: The service agent ID taken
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
- Learn how to [query Cloud SQL data](/bigquery/docs/cloud-sql-federated-queries).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
