# Understand text with the ML. UNDERSTAND_ TEXT function Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/understand-text

- On this page
- [Objectives](#objectives)
- [Costs](#costs)
- [Before you begin](#before-you-begin)
- [Create a dataset](#create_a_dataset)
- [Create a connection](#create_a_connection)
- [Grant permissions to the connection's service account](#grant-permissions)
- [Create the remote model](#create_the_remote_model)
- [Understand text](#understand_text)
- [Clean up](#clean-up)
  - [Delete the project](#delete_the_project)
  - [Delete individual resources](#delete_individual_resources)
- [What's next](#whats-next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


# Understand text with the ML.UNDERSTAND\_TEXT function Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [Objectives](#objectives)
- [Costs](#costs)
- [Before you begin](#before-you-begin)
- [Create a dataset](#create_a_dataset)
- [Create a connection](#create_a_connection)
- [Grant permissions to the connection's service account](#grant-permissions)
- [Create the remote model](#create_the_remote_model)
- [Understand text](#understand_text)
- [Clean up](#clean-up)
  - [Delete the project](#delete_the_project)
  - [Delete individual resources](#delete_individual_resources)
- [What's next](#whats-next)

The
[`ML.UNDERSTAND_TEXT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-understand-text)
lets you analyze unstructured text directly in BigQuery. You can
evaluate customer sentiment, identify key entities, and inspect text syntax
without building separate data processing pipelines. The function uses a
BigQuery ML
[remote model](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service)
to connect BigQuery to the Cloud Natural Language API.

In this tutorial, you create a remote model over the Cloud Natural Language API and perform
sentiment analysis and entity analysis on a public dataset of movie reviews.

## Objectives

- Create a dataset and a Cloud resource connection.
- Grant permissions to the connection's service account.
- Create a BigQuery ML remote model.
- Analyze text sentiment and extract entities by using the
  `ML.UNDERSTAND_TEXT` function.

## Costs

In this document, you use the following billable components of Google Cloud:

- **BigQuery**: You incur costs for the data that you
  process in BigQuery.
- **Cloud Natural Language API**: You incur costs for calls to the
  Natural Language API service that's represented by the remote model.

To generate a cost estimate based on your projected usage,
use the [pricing calculator](/products/calculator).

New Google Cloud users might be eligible for a [free trial](/free).

For more information, see
[BigQuery pricing](https://cloud.google.com/bigquery/pricing)
and
[Natural Language API pricing](https://cloud.google.com/natural-language/pricing).

## Before you begin

[Console](#console)  [gcloud](#gcloud)

- Sign in to your Google Cloud account. If you're new to
  Google Cloud, [create an account](https://console.cloud.google.com/freetrial) to evaluate how our products perform in
  real-world scenarios. New customers also get $300 in free credits to
  run, test, and deploy workloads.
- In the Google Cloud console, on the project selector page,
  select or create a Google Cloud project.

  **Roles required to select or create a project**
  - **Select a project**: Selecting a project doesn't require a specific
    IAM role—you can select any project that you've been
    granted a role on.
  - **Create a project**: To create a project, you need the Project Creator role
    (`roles/resourcemanager.projectCreator`), which contains the
    `resourcemanager.projects.create` permission. [Learn how to grant
    roles](/iam/docs/granting-changing-revoking-access).
  **Note**: If you don't plan to keep the
  resources that you create in this procedure, create a project instead of
  selecting an existing project. After you finish these steps, you can
  delete the project, removing all resources associated with the project.

  [Go to project selector](https://console.cloud.google.com/projectselector2/home/dashboard)
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the BigQuery, BigQuery Connection API, and Cloud Natural Language API APIs, if any are not already enabled.

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  [Enable the APIs](https://console.cloud.google.com/apis/enableflow?apiid=bigquery.googleapis.com,bigqueryconnection.googleapis.com,language.googleapis.com)

- In the Google Cloud console, on the project selector page,
  select or create a Google Cloud project.

  **Roles required to select or create a project**
  - **Select a project**: Selecting a project doesn't require a specific
    IAM role—you can select any project that you've been
    granted a role on.
  - **Create a project**: To create a project, you need the Project Creator role
    (`roles/resourcemanager.projectCreator`), which contains the
    `resourcemanager.projects.create` permission. [Learn how to grant
    roles](/iam/docs/granting-changing-revoking-access).
  **Note**: If you don't plan to keep the
  resources that you create in this procedure, create a project instead of
  selecting an existing project. After you finish these steps, you can
  delete the project, removing all resources associated with the project.

  [Go to project selector](https://console.cloud.google.com/projectselector2/home/dashboard)
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the BigQuery, BigQuery Connection API, and Cloud Natural Language API APIs, if any are not already enabled.

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  [Enable the APIs](https://console.cloud.google.com/apis/enableflow?apiid=bigquery.googleapis.com,bigqueryconnection.googleapis.com,language.googleapis.com)

1. Make sure that you have the following role or roles on the project:
   **BigQuery Admin**,
   **Project IAM Admin**.

   #### Check for the roles
   1. In the Google Cloud console, go to the **IAM** page.

      [Go to IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project)
   2. Select the project.
   3. In the **Principal** column, find all rows that identify you or a group that
      you're included in. To learn which groups you're included in, contact your
      administrator.
   4. For all rows that specify or include you, check the **Role** column to see whether
      the list of roles includes the required roles.
   #### Grant the roles
   1. In the Google Cloud console, go to the **IAM** page.

      [Go to IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project)
   2. Select the project.
   3. Click person\_add **Grant access**.
   4. In the **New principals** field, enter your user identifier.
      This is typically the email address for a Google Account.
   5. Click **Select a role**, then search for the role.
   6. To grant additional roles, click add **Add
      another role** and add each additional role.
   7. Click **Save**.

- Sign in to your Google Cloud account. If you're new to
  Google Cloud, [create an account](https://console.cloud.google.com/freetrial) to evaluate how our products perform in
  real-world scenarios. New customers also get $300 in free credits to
  run, test, and deploy workloads.
- [Install](/sdk/docs/install) the Google Cloud CLI.
- If you're using an external identity provider (IdP), you must first
  [sign in to the gcloud CLI with your federated identity](/iam/docs/workforce-log-in-gcloud).
- To [initialize](/sdk/docs/initializing) the gcloud CLI, run the following command:

  ```
  gcloud init
  ```
- [Create or select a Google Cloud project](https://cloud.google.com/resource-manager/docs/creating-managing-projects).

  **Roles required to select or create a project**
  - **Select a project**: Selecting a project doesn't require a specific
    IAM role—you can select any project that you've been
    granted a role on.
  - **Create a project**: To create a project, you need the Project Creator role
    (`roles/resourcemanager.projectCreator`), which contains the
    `resourcemanager.projects.create` permission. [Learn how to grant
    roles](/iam/docs/granting-changing-revoking-access).
  **Note**: If you don't plan to keep the
  resources that you create in this procedure, create a project instead of
  selecting an existing project. After you finish these steps, you can
  delete the project, removing all resources associated with the project.
  - Create a Google Cloud project:

    ```
    gcloud projects create PROJECT_ID
    ```

    Replace `PROJECT_ID` with a name for the Google Cloud project you are creating.
  - Select the Google Cloud project that you created:

    ```
    gcloud config set project PROJECT_ID
    ```

    Replace `PROJECT_ID` with your Google Cloud project name.
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the BigQuery, BigQuery Connection API, and Cloud Natural Language API APIs, if any are not already enabled:

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  ```
  gcloud services enable bigquery.googleapis.com bigqueryconnection.googleapis.com language.googleapis.com
  ```

- [Install](/sdk/docs/install) the Google Cloud CLI.
- If you're using an external identity provider (IdP), you must first
  [sign in to the gcloud CLI with your federated identity](/iam/docs/workforce-log-in-gcloud).
- To [initialize](/sdk/docs/initializing) the gcloud CLI, run the following command:

  ```
  gcloud init
  ```
- [Create or select a Google Cloud project](https://cloud.google.com/resource-manager/docs/creating-managing-projects).

  **Roles required to select or create a project**
  - **Select a project**: Selecting a project doesn't require a specific
    IAM role—you can select any project that you've been
    granted a role on.
  - **Create a project**: To create a project, you need the Project Creator role
    (`roles/resourcemanager.projectCreator`), which contains the
    `resourcemanager.projects.create` permission. [Learn how to grant
    roles](/iam/docs/granting-changing-revoking-access).
  **Note**: If you don't plan to keep the
  resources that you create in this procedure, create a project instead of
  selecting an existing project. After you finish these steps, you can
  delete the project, removing all resources associated with the project.
  - Create a Google Cloud project:

    ```
    gcloud projects create PROJECT_ID
    ```

    Replace `PROJECT_ID` with a name for the Google Cloud project you are creating.
  - Select the Google Cloud project that you created:

    ```
    gcloud config set project PROJECT_ID
    ```

    Replace `PROJECT_ID` with your Google Cloud project name.
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the BigQuery, BigQuery Connection API, and Cloud Natural Language API APIs, if any are not already enabled:

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  ```
  gcloud services enable bigquery.googleapis.com bigqueryconnection.googleapis.com language.googleapis.com
  ```

1. Grant roles to your user account. Run the following command once for each of the following
   IAM roles:
   `roles/bigquery.admin,
   roles/resourcemanager.projectIamAdmin`

   ```
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   Replace the following:

   - `PROJECT_ID`: Your project ID.
   - `USER_IDENTIFIER`: The identifier for your user
     account. For example, `myemail@example.com`.
   - `ROLE`: The IAM role that you grant to your user account.

## Create a dataset

To create a BigQuery dataset, select one of the following
options:

[Console](#console)[bq](#bq) [API](#api)

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the left pane, click explore
   **Explorer**:

   If you don't see the left pane, click last\_page
   **Expand left pane** to open the pane.
3. In **Explorer**, expand your project, and then click **Datasets**.
4. On the **Datasets** page, click add
   **Create dataset**.
5. In the **Create dataset** pane, do the following:

   - For **Dataset ID**, enter `bqml_tutorial`.
   - For **Data location**, select **US**.

   Leave the remaining default settings as they are.
6. Click **Create dataset**.

To create a new dataset, use the
[`bq mk --dataset` command](/bigquery/docs/reference/bq-cli-reference#mk-dataset).

1. Create a dataset named `bqml_tutorial` with the data location set to `US`:

   ```
   bq mk --dataset \
     --location=US \
     --description "BigQuery ML tutorial dataset." \
     bqml_tutorial
   ```
2. Confirm that the dataset was created:

   ```
   bq ls
   ```

Call the [`datasets.insert`](/bigquery/docs/reference/rest/v2/datasets/insert)
method with a defined [dataset resource](/bigquery/docs/reference/rest/v2/datasets):

```
{
  "datasetReference": {
     "datasetId": "bqml_tutorial"
  }
}
```

## Create a connection

Create a
[Cloud resource connection](/bigquery/docs/create-cloud-resource-connection) in
the `US` multiregion, where you created the dataset. Then get the connection's
service account.

Select one of the following options:

[Console](#console)  [SQL](#sql)  [bq](#bq)  [Python](#python)  [Node.js](#node.js)  [Java](#java)  [Terraform](#terraform)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the left pane, click explore
   **Explorer**:

   If you don't see the left pane, click last\_page
   **Expand left pane** to open the pane.
3. In the **Explorer** pane, expand your project name, and then click
   **Connections**.
4. On the **Connections** page, click **Create connection**.
5. For **Connection type**, choose **Vertex AI remote models, remote
   functions, BigLake and Spanner (Cloud Resource)**.
6. In the **Connection ID** field, enter a name for your connection.
7. For **Location type**, select a location for your connection. The
   connection should be colocated with your other resources such as
   datasets.
8. Click **Create connection**.
9. Click **Go to connection**.
10. In the **Connection info** pane, copy the service account ID for use in
    a later step.

Use the [`CREATE CONNECTION` statement](/bigquery/docs/reference/standard-sql/data-definition-language#create_connection_statement):

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, enter the following statement:

   ```
   CREATE CONNECTION [IF NOT EXISTS] `CONNECTION_NAME`
   OPTIONS (
     connection_type = "CLOUD_RESOURCE",
     friendly_name = "FRIENDLY_NAME",
     description = "DESCRIPTION"
     );
   ```

   Replace the following:

   - `CONNECTION_NAME`: the name of the connection in
     either the
     `PROJECT_ID.LOCATION.CONNECTION_ID`,
     `LOCATION.CONNECTION_ID`, or
     `CONNECTION_ID` format. If the project or location
     are omitted, then they are inferred from the project and location where
     the statement is run.
   - `FRIENDLY_NAME` (optional): a descriptive name for
     the connection.
   - `DESCRIPTION` (optional): a description of the
     connection.
3. Click play\_circle **Run**.

For more information about how to run queries, see [Run an interactive query](/bigquery/docs/running-queries#queries).

1. In a command-line environment, create a connection:

   ```
   bq mk --connection --location=REGION --project_id=PROJECT_ID \
       --connection_type=CLOUD_RESOURCE CONNECTION_ID
   ```

   The `--project_id` parameter overrides the default project.

   Replace the following:

   - `REGION`: your
     [connection region](/bigquery/docs/locations#supported_locations)
   - `PROJECT_ID`: your Google Cloud project ID
   - `CONNECTION_ID`: an ID for your
     connection

   When you create a connection resource, BigQuery creates a
   unique system service account and associates it with the connection.

   **Troubleshooting**: If you get the following connection error,
   [update the Google Cloud SDK](/sdk/docs/quickstart):

   ```
   Flags parsing error: flag --connection_type=CLOUD_RESOURCE: value should be one of...
   ```
2. Retrieve and copy the service account ID for use in a later
   step:

   ```
   bq show --connection PROJECT_ID.REGION.CONNECTION_ID
   ```

   The output is similar to the following:

   ```
   name                          properties
   1234.REGION.CONNECTION_ID     {"serviceAccountId": "connection-1234-9u56h9@gcp-sa-bigquery-condel.iam.gserviceaccount.com"}
   ```

Before trying this sample, follow the Python setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Python API
reference documentation](/python/docs/reference/bigquery/latest).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
import google.api_core.exceptions
from google.cloud import bigquery_connection_v1

client = bigquery_connection_v1.ConnectionServiceClient()


def create_connection(
    project_id: str,
    location: str,
    connection_id: str,
):
    """Creates a BigQuery connection to a Cloud Resource.

    Cloud Resource connection creates a service account which can then be
    granted access to other Google Cloud resources for federated queries.

    Args:
        project_id: The Google Cloud project ID.
        location: The location of the connection (for example, "us-central1").
        connection_id: The ID of the connection to create.
    """

    parent = client.common_location_path(project_id, location)

    connection = bigquery_connection_v1.Connection(
        friendly_name="Example Connection",
        description="A sample connection for a Cloud Resource.",
        cloud_resource=bigquery_connection_v1.CloudResourceProperties(),
    )

    try:
        created_connection = client.create_connection(
            parent=parent, connection_id=connection_id, connection=connection
        )
        print(f"Successfully created connection: {created_connection.name}")
        print(f"Friendly name: {created_connection.friendly_name}")
        print(
            f"Service Account: {created_connection.cloud_resource.service_account_id}"
        )

    except google.api_core.exceptions.AlreadyExists:
        print(f"Connection with ID '{connection_id}' already exists.")
        print("Please use a different connection ID.")
    except Exception as e:
        print(f"An unexpected error occurred while creating the connection: {e}")
```

Before trying this sample, follow the Node.js setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Node.js API
reference documentation](https://googleapis.dev/nodejs/bigquery/latest/index.html).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
const {ConnectionServiceClient} =
  require('@google-cloud/bigquery-connection').v1;
const {status} = require('@grpc/grpc-js');

const client = new ConnectionServiceClient();

/**
 * Creates a new BigQuery connection to a Cloud Resource.
 *
 * A Cloud Resource connection creates a service account that can be granted access
 * to other Google Cloud resources.
 *
 * @param {string} projectId The Google Cloud project ID. for example, 'example-project-id'
 * @param {string} location The location of the project to create the connection in. for example, 'us-central1'
 * @param {string} connectionId The ID of the connection to create. for example, 'example-connection-id'
 */
async function createConnection(projectId, location, connectionId) {
  const parent = client.locationPath(projectId, location);

  const connection = {
    friendlyName: 'Example Connection',
    description: 'A sample connection for a Cloud Resource',
    // The service account for this cloudResource will be created by the API.
    // Its ID will be available in the response.
    cloudResource: {},
  };

  const request = {
    parent,
    connectionId,
    connection,
  };

  try {
    const [response] = await client.createConnection(request);

    console.log(`Successfully created connection: ${response.name}`);
    console.log(`Friendly name: ${response.friendlyName}`);

    console.log(`Service Account: ${response.cloudResource.serviceAccountId}`);
  } catch (err) {
    if (err.code === status.ALREADY_EXISTS) {
      console.log(`Connection '${connectionId}' already exists.`);
    } else {
      console.error(`Error creating connection: ${err.message}`);
    }
  }
}
```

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
import com.google.api.gax.rpc.AlreadyExistsException;
import com.google.api.gax.rpc.ApiException;
import com.google.cloud.bigquery.connection.v1.CloudResourceProperties;
import com.google.cloud.bigquery.connection.v1.Connection;
import com.google.cloud.bigquery.connection.v1.CreateConnectionRequest;
import com.google.cloud.bigquery.connection.v1.LocationName;
import com.google.cloud.bigqueryconnection.v1.ConnectionServiceClient;
import java.io.IOException;

public class CreateConnection {

  /**
   * Creates a BigQuery connection to a Cloud Resource. A Cloud Resource connection provisions a
   * service account that can be granted access to other Google Cloud resources for federated
   * queries.
   *
   * @param projectId The Google Cloud project ID (for example, "example-project-id").
   * @param location The geographic location of the connection (for example, "us-central1").
   * @param connectionId The ID of the connection to create (for example, "example-connection-id").
   */
  public static void createConnection(String projectId, String location, String connectionId) {
    LocationName parent = LocationName.of(projectId, location);

    // CloudResourceProperties provisions a managed Google Cloud service account on creation.
    CloudResourceProperties cloudResourceProperties = CloudResourceProperties.newBuilder().build();
    Connection connection =
        Connection.newBuilder()
            .setFriendlyName("Example Connection")
            .setDescription("Cloud Resource connection for federated queries.")
            .setCloudResource(cloudResourceProperties)
            .build();

    CreateConnectionRequest request =
        CreateConnectionRequest.newBuilder()
            .setParent(parent.toString())
            .setConnectionId(connectionId)
            .setConnection(connection)
            .build();

    try (ConnectionServiceClient client = ConnectionServiceClient.create()) {
      Connection response = client.createConnection(request);

      System.out.printf("Successfully created connection: %s%n", response.getName());
      System.out.printf("Friendly name: %s%n", response.getFriendlyName());
      System.out.printf(
          "Service Account: %s%n", response.getCloudResource().getServiceAccountId());
    } catch (AlreadyExistsException err) {
      System.err.printf(
          "error: connection '%s' already exists in location '%s' for project '%s': %s%n",
          connectionId, location, projectId, err.getMessage());
    } catch (ApiException | IOException err) {
      System.err.printf(
          "error: failed to create connection '%s' in location '%s' for project '%s': %s%n",
          connectionId, location, projectId, err.getMessage());
    }
  }
```

Use the
[`google_bigquery_connection`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/bigquery_connection)
resource.

**Note:** To create BigQuery objects using Terraform, you must
enable the [Cloud Resource Manager API](/resource-manager/reference/rest).

To authenticate to BigQuery, set up Application Default
Credentials. For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

The following example creates a Cloud resource connection named
`my_cloud_resource_connection` in the `US` region:

```
# This queries the provider for project information.
data "google_project" "default" {}

# This creates a cloud resource connection in the US region named my_cloud_resource_connection.
# Note: The cloud resource nested object has only one output field - serviceAccountId.
resource "google_bigquery_connection" "default" {
  connection_id = "my_cloud_resource_connection"
  project       = data.google_project.default.project_id
  location      = "US"
  cloud_resource {}
}
```

To apply your Terraform configuration in a Google Cloud project, complete the steps in the
following sections.

## Prepare Cloud Shell

1. Launch [Cloud Shell](https://shell.cloud.google.com/).
2. Set the default Google Cloud project
   where you want to apply your Terraform configurations.

   You only need to run this command once per project, and you can run it in any directory.

   ```
   export GOOGLE_CLOUD_PROJECT=PROJECT_ID
   ```

   Environment variables are overridden if you set explicit values in the Terraform
   configuration file.

## Prepare the directory

Each Terraform configuration file must have its own directory (also
called a *root module*).

1. In [Cloud Shell](https://shell.cloud.google.com/), create a directory and a new
   file within that directory. The filename must have the
   `.tf` extension—for example `main.tf`. In this
   tutorial, the file is referred to as `main.tf`.

   ```
   mkdir DIRECTORY && cd DIRECTORY && touch main.tf
   ```
2. If you are following a tutorial, you can copy the sample code in each section or step.

   Copy the sample code into the newly created `main.tf`.

   Optionally, copy the code from GitHub. This is recommended
   when the Terraform snippet is part of an end-to-end solution.
3. Review and modify the sample parameters to apply to your environment.
4. Save your changes.
5. Initialize Terraform. You only need to do this once per directory.

   ```
   terraform init
   ```

   Optionally, to use the latest Google provider version, include the `-upgrade`
   option:

   ```
   terraform init -upgrade
   ```

## Apply the changes

1. Review the configuration and verify that the resources that Terraform is going to create or
   update match your expectations:

   ```
   terraform plan
   ```

   Make corrections to the configuration as necessary.
2. Apply the Terraform configuration by running the following command and entering `yes`
   at the prompt:

   ```
   terraform apply
   ```

   Wait until Terraform displays the "Apply complete!" message.
3. [Open your Google Cloud project](https://console.cloud.google.com/) to view
   the results. In the Google Cloud console, navigate to your resources in the UI to make sure
   that Terraform has created or updated them.

**Note:** Terraform samples typically assume that the required APIs are
enabled in your Google Cloud project.

## Grant permissions to the connection's service account

Select one of the following options:

[Console](#console) [gcloud](#gcloud)

1. Go to the **IAM & Admin** page.

   [Go to IAM & Admin](https://console.cloud.google.com/project/_/iam-admin)
2. Click person\_add **Add**.

   The **Add principals** dialog opens.
3. In the **New principals** field, enter the service account ID that you
   copied earlier.
4. In the **Select a role** field, select **Service Usage**, and then
   select **Service Usage Consumer**.
5. Click **Add another role**.
6. In the **Select a role** field, select **BigQuery**, and then
   select **BigQuery Connection User**.
7. Click **Save**.

Use the
[`gcloud projects add-iam-policy-binding` command](/sdk/gcloud/reference/projects/add-iam-policy-binding):

```
gcloud projects add-iam-policy-binding 'PROJECT_NUMBER' --member='serviceAccount:MEMBER' --role='roles/serviceusage.serviceUsageConsumer' --condition=None
gcloud projects add-iam-policy-binding 'PROJECT_NUMBER' --member='serviceAccount:MEMBER' --role='roles/bigquery.connectionUser' --condition=None
```

Replace the following:

- `PROJECT_NUMBER`: your project number.
- `MEMBER`: the service account ID that you
  copied earlier.

Failure to grant the permission results in an error.

## Create the remote model

Use the
[`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service)
statement to create a remote model that represents the hosted
Cloud Natural Language API:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following statement:

   ```
   CREATE OR REPLACE MODEL `bqml_tutorial.nlp_model`
     REMOTE WITH CONNECTION `LOCATION.CONNECTION_ID`
     OPTIONS (REMOTE_SERVICE_TYPE = 'CLOUD_AI_NATURAL_LANGUAGE_V1');
   ```

   Replace the following:

   - `LOCATION`: the connection location
   - `CONNECTION_ID`: the ID of your
     BigQuery connection

     When you
     [view the connection details](/bigquery/docs/working-with-connections#view-connections)
     in the Google Cloud console, this is the value in the last section
     of the fully qualified connection ID that is shown in
     **Connection ID**, for example
     `projects/myproject/locations/connection_location/connections/myconnection`

   The query takes several seconds to complete, after which the model
   `nlp_model` appears in the `bqml_tutorial` dataset. There are no query
   results.

## Understand text

Use the
[`ML.UNDERSTAND_TEXT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-understand-text)
and the remote model to analyze text from a public dataset of movie reviews:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following statement to perform sentiment
   analysis on five movie reviews:

   ```
   SELECT
     *
   FROM
     ML.UNDERSTAND_TEXT(
       MODEL `bqml_tutorial.nlp_model`,
       (
         SELECT
           review AS text_content
         FROM
           `bigquery-public-data.imdb.reviews`
         LIMIT 5
       ),
       STRUCT('ANALYZE_SENTIMENT' AS nlu_option));
   ```

   The output is similar to the following:

   ```
   +------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------+
   | text_content                             | ml_understand_text_result                                                                                                                          | ml_understand_text_status |
   +------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------+
   | Once again Mr. Costner has dragged out   | {"document_sentiment":{"magnitude":0.8,"score":-0.7},"language":"en","sentences":[{"sentiment":{"magnitude":0.8,"score":-0.7},"text":{...}}]}      |                           |
   | This movie is amazing because the fact...| {"document_sentiment":{"magnitude":0.9,"score":0.8},"language":"en","sentences":[{"sentiment":{"magnitude":0.9,"score":0.8},"text":{...}}]}        |                           |
   | ...                                      | ...                                                                                                                                                | ...                       |
   +------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------+
   ```

   A positive score indicates a positive sentiment, while a negative score
   indicates a negative sentiment. The magnitude indicates the strength of the
   sentiment.
3. In the query editor, run the following statement to perform entity
   analysis on five movie reviews:

   ```
   SELECT
     *
   FROM
     ML.UNDERSTAND_TEXT(
       MODEL `bqml_tutorial.nlp_model`,
       (
         SELECT
           review AS text_content
         FROM
           `bigquery-public-data.imdb.reviews`
         LIMIT 5
       ),
       STRUCT('ANALYZE_ENTITIES' AS nlu_option));
   ```

   The output is similar to the following:

   ```
   +------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------+
   | text_content                             | ml_understand_text_result                                                                                                                          | ml_understand_text_status |
   +------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------+
   | Once again Mr. Costner has dragged out...| {"entities":[{"mentions":[{"text":{"begin_offset":-1,"content":"Costner"},"type":"PROPER"},{"text":{"begin_offset":-1,"content":"Mr."},"type"...]  |                           |
   | This movie is amazing because the fact...| {"entities":[{"mentions":[{"text":{"begin_offset":-1,"content":"people"},"type":"COMMON"}],"name":"people","salience":0.37163052,"type":...]       |                           |
   | ...                                      | ...                                                                                                                                                | ...                       |
   +------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------+---------------------------+
   ```

   The output shows the entities that are identified in the text, the type of
   entity, and the salience of the entity. Salience indicates how important
   the entity is to the text.

## Clean up

To avoid incurring charges to your Google Cloud account for the resources used in this
tutorial, either delete the project that contains the resources, or keep the project and
delete the individual resources.

### Delete the project

**Caution**: Deleting a project has the following effects:

- **Everything in the project is deleted.** If you used an existing project for
  the tasks in this document, when you delete it, you also delete any other work you've
  done in the project.
- **Custom project IDs are lost.**
  When you created this project, you might have created a custom project ID that you want to use in
  the future. To preserve the URLs that use the project ID, such as an `appspot.com`
  URL, delete selected resources inside the project instead of deleting the whole project.

If you plan to explore multiple architectures, tutorials, or quickstarts, reusing projects
can help you avoid exceeding project quota limits.

Delete a Google Cloud project:

```
gcloud projects delete PROJECT_ID
```

### Delete individual resources

If you want to reuse the project, then delete the resources that you created
for the tutorial.

[Console](#console)  [gcloud](#gcloud)

1. Delete the dataset. Deleting the dataset also deletes the remote model:

   1. In the **Explorer** pane, expand your project and click **Datasets**.
   2. In the **Datasets** list, click the `bqml_tutorial` dataset.
   3. In the details pane, click delete
      **Delete**.
   4. In the **Delete dataset** dialog, click **Delete**.
2. Delete the connection:

   1. In the **Explorer** pane, expand your project and click **Connections**.
   2. In the **Connections** list, click the connection that you created.
   3. In the details pane, click delete
      **Delete**.
   4. In the **Delete connection** dialog, enter `delete` to confirm deletion.
   5. Click **Delete**.

1. Delete the `bqml_tutorial` dataset and the remote model:

   ```
   bq rm --dataset --recursive bqml_tutorial
   ```
2. Delete the connection:

   ```
   bq rm --connection <var>PROJECT_ID</var>.<var>LOCATION</var>.<var>CONNECTION_ID</var>
   ```

   Replace the following:

   - `<var>PROJECT_ID</var>`: your Google Cloud project ID
   - `<var>LOCATION</var>`: the connection location
   - `<var>CONNECTION_ID</var>`: the connection ID

## What's next

- Learn more about the
  [`ML.UNDERSTAND_TEXT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-understand-text).
- For more information about model inference in BigQuery ML, see
  [Model inference overview](/bigquery/docs/reference/standard-sql/inference-overview).
- For more information about using Cloud AI APIs to perform AI tasks, see
  [AI application overview](/bigquery/docs/ai-application-overview).
- For information about supported SQL statements and functions for generative
  AI models, see
  [End-to-end user journeys for generative AI models](/bigquery/docs/e2e-journey-genai).
- Try the
  [Unstructured data analytics with BigQuery ML and
  Gemini Enterprise Agent Platform pre-trained models](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/bigquery_ml/bq_ml_with_vision_translation_nlp.ipynb) notebook.

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
