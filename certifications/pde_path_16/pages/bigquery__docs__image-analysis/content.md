# Analyze images Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/image-analysis

- On this page
- [Objectives](#objectives)
- [Costs](#costs)
- [Before you begin](#before_you_begin)
  - [Required roles](#required_roles)
- [Prepare the environment](#prepare_the_environment)
  - [Create a reservation](#create_a_reservation)
  - [Assign the reservation](#assign_the_reservation)
- [Create a dataset](#create_a_dataset)
- [Create the object table](#create_the_object_table)
- [Create the remote model](#create_the_remote_model)
- [Analyze the movie posters](#analyze_the_movie_posters)
- [Format the model output](#format_the_model_output)
  - [Delete the project](#delete_the_project)
  - [Delete individual resources](#delete_individual_resources)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Objectives](#objectives)
- [Costs](#costs)
- [Before you begin](#before_you_begin)
  - [Required roles](#required_roles)
- [Prepare the environment](#prepare_the_environment)
  - [Create a reservation](#create_a_reservation)
  - [Assign the reservation](#assign_the_reservation)
- [Create a dataset](#create_a_dataset)
- [Create the object table](#create_the_object_table)
- [Create the remote model](#create_the_remote_model)
- [Analyze the movie posters](#analyze_the_movie_posters)
- [Format the model output](#format_the_model_output)
  - [Delete the project](#delete_the_project)
  - [Delete individual resources](#delete_individual_resources)
- [What's next](#whats_next)

# Analyze images Stay organized with collections Save and categorize content based on your preferences.

This tutorial shows you how to gain insights from unstructured image data by integrating BigQuery ML with Gemini. In the tutorial, you
create a
[remote model](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model)
based on
[gemini-2.5-flash](/vertex-ai/generative-ai/docs/learn/models#gemini-models)
and use the
[`AI.GENERATE_TEXT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-text)
function to automatically extract metadata, such as titles and release years,
from a collection of movie posters.

## Objectives

- Create a
  [BigQuery object table](/bigquery/docs/object-table-introduction)
  over image data in a Cloud Storage bucket.
- Create a BigQuery ML remote model that targets the
  Gemini Enterprise Agent Platform `gemini-2.5-flash` model.
- Use the remote model with the `AI.GENERATE_TEXT` function
  to identify the movies associated with a set of movie posters.

## Costs

This tutorial uses the following billable components of Google Cloud:

- [BigQuery ML](https://cloud.google.com/bigquery/pricing)
- [Gemini Enterprise Agent Platform](/vertex-ai/generative-ai/pricing)

To generate a cost estimate based on your projected usage, use the
[pricing calculator](https://cloud.google.com/products/calculator).

When you finish the tasks that are described in this document, you can avoid
continued billing by deleting the resources that you created. For more information, see
[Clean up](#clean-up).

## Before you begin

1. In the Google Cloud console, on the project selector page,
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
2. [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
3. Enable the BigQuery, BigQuery Connection, and Agent Platform API APIs, if any are not already enabled.

   **Roles required to enable APIs**

   To enable APIs, you need the `serviceusage.services.enable` permission. If you
   created the project, then you likely already have this permission through the
   Owner role (`roles/owner`). Otherwise, you can get this permission through the
   Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
   [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

   [Enable the APIs](https://console.cloud.google.com/apis/enableflow?apiid=bigquery.googleapis.com,bigqueryconnection.googleapis.com,aiplatform.googleapis.com)

### Required roles

To run this tutorial, you need the following Identity and Access Management (IAM)
roles:

- Create and use BigQuery datasets, connections, and models:
  BigQuery Admin (`roles/bigquery.admin`).
- Grant permissions to the connection's service account: Project IAM Admin
  (`roles/resourcemanager.projectIamAdmin`).

These predefined roles contain the permissions required to perform the tasks in
this document. To see the exact permissions that are required, expand the
**Required permissions** section:

#### Required permissions

- Create a dataset: `bigquery.datasets.create`
- Create, delegate, and use a connection:
  `bigquery.connections.*`
- Set the default connection: `bigquery.config.*`
- Set service account permissions:
  `resourcemanager.projects.getIamPolicy` and
  `resourcemanager.projects.setIamPolicy`
- Create an object table:
  `bigquery.tables.create` and
  `bigquery.tables.update`
- Create a model and run inference:
  - `bigquery.jobs.create`
  - `bigquery.models.create`
  - `bigquery.models.getData`
  - `bigquery.models.updateData`
  - `bigquery.models.updateMetadata`

You might also be able to get these permissions with
[custom roles](/iam/docs/creating-custom-roles) or other
[predefined roles](/iam/docs/roles-overview#predefined).

## Prepare the environment

To perform BigQuery ML inference on object tables using
[gemini-2.5-flash](/vertex-ai/generative-ai/docs/learn/models#gemini-models),
you must assign a BigQuery reservation to your
project. If there's already a reservation assigned to your project, you can skip
this step.

### Create a reservation

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the navigation menu, click **Workload management**.
3. Click **Create reservation**.
4. On the **Create reservation** page, do the following:

   1. For **Reservation name**, enter `bqml-tutorial-reservation`.
   2. For **Location**, select **us (multiple regions in United States)**.
   3. Leave the remaining default settings as they are, and click **Save**.

### Assign the reservation

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the navigation menu, click **Workload management**.
3. In the **Slot reservations** table, find the reservation that you want to assign to your project.
4. Click more\_vert **View actions > Create assignment**.
5. In **Create an assignment**, click **Browse** and select your project.
6. For **Job type**, select **QUERY**. This selection ensures that your SQL
   queries use this reservation's slots.
7. Click **Create**.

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

## Create the object table

Create an object table over the movie poster images in the public
Cloud Storage [bucket](https://console.cloud.google.com/storage/browser/cloud-samples-data/vertex-ai/dataset-management/datasets/classic-movie-posters;tab=objects?prefix=&forceOnObjectsSortingFiltering=false).
The object table lets you analyze the images without moving them
from Cloud Storage.

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following query to create the object table:

   ```
   CREATE OR REPLACE EXTERNAL TABLE `bqml_tutorial.movie_posters`
     WITH CONNECTION DEFAULT
     OPTIONS (
       object_metadata = 'SIMPLE',
       uris =
         ['gs://cloud-samples-data/vertex-ai/dataset-management/datasets/classic-movie-posters/*']);
   ```

## Create the remote model

Create a remote model that represents an Agent Platform
`gemini-2.5-flash` model:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following query to create the remote model:

   ```
   CREATE OR REPLACE MODEL `bqml_tutorial.gemini-vision`
     REMOTE WITH CONNECTION DEFAULT
     OPTIONS (ENDPOINT = 'gemini-2.5-flash');
   ```

   The query might take a few minutes to complete, after which the
   `gemini-vision` model appears in the `bqml_tutorial` dataset in the
   **Explorer** pane.
   Because the query uses a `CREATE MODEL` statement to create a model, there
   are no query results.

## Analyze the movie posters

Use the remote model to analyze the movie posters and determine what movie each
poster represents, and then write this data to a table.

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following query to analyze the movie poster
   images:

   ```
   CREATE OR REPLACE TABLE
     `bqml_tutorial.movie_posters_results` AS (
     SELECT
       uri,
      result
     FROM
       AI.GENERATE_TEXT( MODEL `bqml_tutorial.gemini-vision`,
         TABLE `bqml_tutorial.movie_posters`,
         STRUCT( 0.2 AS temperature,
           'For the movie represented by this poster, what is the movie title and year of release? Answer in JSON format with two keys: title, year. title should be string, year should be integer.' AS PROMPT)));
   ```
3. In the query editor, run the following statement to view the table data:

   ```
   SELECT * FROM `bqml_tutorial.movie_posters_results`;
   ```

   The output is similar to the following:

   ```
   +--------------------------------------------+----------------------------------+
   | uri                                        | result                           |
   +--------------------------------------------+----------------------------------+
   | gs://cloud-samples-data/vertex-ai/dataset- | json                          |
   | management/datasets/classic-movie-         | {                                |
   | posters/little_annie_rooney.jpg            |  "title": "Little Annie Rooney", |
   |                                            |  "year": 1912                    |
   |                                            | }                                |
   |                                            |                              |
   +--------------------------------------------+----------------------------------+
   | gs://cloud-samples-data/vertex-ai/dataset- | json                          |
   | management/datasets/classic-movie-         | {                                |
   | posters/mighty_like_a_mouse.jpg            |  "title": "Mighty Like a Moose", |
   |                                            |  "year": 1926                    |
   |                                            | }                                |
   |                                            |                              |
   +--------------------------------------------+----------------------------------+
   | gs://cloud-samples-data/vertex-ai/dataset- | json                          |
   | management/datasets/classic-movie-         | {                                |
   | posters/brown_of_harvard.jpeg              |  "title": "Brown of Harvard",    |
   |                                            |  "year": 1926                    |
   |                                            | }                                |
   |                                            |                              |
   +--------------------------------------------+----------------------------------+
   ```

## Format the model output

To make the movie title and year data easier to read, format the data returned
by the model.

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following query to format the data:

   ```
   CREATE OR REPLACE TABLE
     `bqml_tutorial.movie_posters_results_formatted` AS (
     SELECT
       uri,
       JSON_QUERY(RTRIM(LTRIM(results.result, " ```json"), "```"), "$.title") AS title,
       JSON_QUERY(RTRIM(LTRIM(results.result, " ```json"), "```"), "$.year") AS year
     FROM
       `bqml_tutorial.movie_posters_results` results );
   ```
3. In the query editor, run the following statement to view the table data:

   ```
   SELECT * FROM `bqml_tutorial.movie_posters_results_formatted`;
   ```

   The output is similar to the following:

   ```
   +--------------------------------------------+----------------------------+------+
   | uri                                        | title                      | year |
   +--------------------------------------------+----------------------------+------+
   | gs://cloud-samples-data/vertex-ai/dataset- | "Barque sortant du port"   | 1895 |
   | management/datasets/classic-movie-         |                            |      |
   | posters/barque_sortant_du_port.jpeg        |                            |      |
   +--------------------------------------------+----------------------------+------+
   | gs://cloud-samples-data/vertex-ai/dataset- | "The Great Train Robbery"  | 1903 |
   | management/datasets/classic-movie-         |                            |      |
   | posters/the_great_train_robbery.jpg        |                            |      |
   +--------------------------------------------+----------------------------+------+
   | gs://cloud-samples-data/vertex-ai/dataset- | "Little Annie Rooney"      | 1912 |
   | management/datasets/classic-movie-         |                            |      |
   | posters/little_annie_rooney.jpg            |                            |      |
   +--------------------------------------------+----------------------------+------+
   ```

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

1. In the Google Cloud console, go to the **Manage resources** page.

   [Go to Manage resources](https://console.cloud.google.com/iam-admin/projects)
2. In the project list, select the project that you
   want to delete, and then click **Delete**.
3. In the dialog, type the project ID, and then click
   **Shut down** to delete the project.

### Delete individual resources

If you want to reuse the project, then delete the resources that you created for
the tutorial.

#### Delete the dataset

[Console](#console)[bq](#bq)

Delete the entire `bqml_tutorial` dataset and all its contents by running the
following SQL command:

```
DROP SCHEMA IF EXISTS `bqml_tutorial` CASCADE;
```

Delete the entire `bqml_tutorial` dataset and all its contents:

```
bq rm -r bqml_tutorial
```

#### Delete the reservation

[Console](#console)[bq](#bq)

If you created a BigQuery reservation as part of this tutorial,
you should remove it to avoid continued slot charges.

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the navigation menu, click **Workload management**.
3. In the **Slot reservations** table, find **`bqml-tutorial-reservation`**.
4. Click more\_vert **View actions** > **Delete**.

If you created a BigQuery reservation named
`bqml-tutorial-reservation` in the `us` location, use the following command to
remove it:

```
bq rm --reservation --location=us bqml-tutorial-reservation
```

#### Delete the connection

[Console](#console)[bq](#bq)

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the left pane, click explore
   **Explorer**, locate your project, and then click **Connections**.
3. In the table, find your connection.
4. Click more\_vert **View actions > Delete**.

Delete the connection:

```
bq rm --connection --location=us CONNECTION_ID
```

Replace
CONNECTION\_ID with the actual ID of your connection.

## What's next

- Learn more about [generative AI functions in BigQuery](/bigquery/docs/generative-ai-overview).
- Learn how to [tune and evaluate a model](/bigquery/docs/tune-evaluate).
- Explore reference architectures, diagrams, and best practices about Google Cloud.
  Take a look at our
  [Cloud Architecture Center](/architecture).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
