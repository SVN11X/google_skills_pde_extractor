# Generate text by using a Gemma open model and the AI. GENERATE_ TEXT function Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/generate-text-tutorial-gemma

- On this page
- [Required permissions](#required_permissions)
- [Costs](#costs)
- [Before you begin](#before_you_begin)
- [Create a dataset](#create_a_dataset)
- [Create the remote model](#create_the_remote_model)
- [Perform keyword extraction](#perform_keyword_extraction)
- [Perform sentiment analysis](#perform_sentiment_analysis)
- [Undeploy model](#undeploy_model)
- [Clean up](#clean_up)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Required permissions](#required_permissions)
- [Costs](#costs)
- [Before you begin](#before_you_begin)
- [Create a dataset](#create_a_dataset)
- [Create the remote model](#create_the_remote_model)
- [Perform keyword extraction](#perform_keyword_extraction)
- [Perform sentiment analysis](#perform_sentiment_analysis)
- [Undeploy model](#undeploy_model)
- [Clean up](#clean_up)

# Generate text by using a Gemma open model and the AI.GENERATE\_TEXT function Stay organized with collections Save and categorize content based on your preferences.

This tutorial shows you how to create a
[remote model](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open)
that's based on the
[Gemma model](/vertex-ai/generative-ai/docs/learn/models#gemma-models),
and then how to use that model with the
[`AI.GENERATE_TEXT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-text)
to extract keywords and perform sentiment analysis on movie reviews from
the `bigquery-public-data.imdb.reviews` public table.

## Required permissions

To run this tutorial, you need the following Identity and Access Management (IAM)
roles:

- Create and use BigQuery datasets, connections, and models:
  BigQuery Admin (`roles/bigquery.admin`).
- Grant permissions to the connection's service account: Project IAM Admin
  (`roles/resourcemanager.projectIamAdmin`).
- Deploy and undeploy models in Gemini Enterprise Agent Platform: Agent Platform Administrator
  (`roles/aiplatform.admin`).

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
- Deploy and undeploy an Agent Platform model:
  - `aiplatform.endpoints.deploy`
  - `aiplatform.endpoints.undeploy`
- Create a model and run inference:
  - `bigquery.jobs.create`
  - `bigquery.models.create`
  - `bigquery.models.getData`
  - `bigquery.models.updateData`
  - `bigquery.models.updateMetadata`

You might also be able to get these permissions with
[custom roles](/iam/docs/creating-custom-roles) or other
[predefined roles](/iam/docs/roles-overview#predefined).

## Costs

In this document, you use the following billable components of Google Cloud:

- **BigQuery ML**: You incur costs for the data that you
  process in BigQuery.
- **Gemini Enterprise Agent Platform**: You incur costs for calls to the
  Agent Platform model that's represented by the remote model.

To generate a cost estimate based on your projected usage,
use the [pricing calculator](/products/calculator).

New Google Cloud users might be eligible for a [free trial](/free).

For more information about BigQuery pricing, see
[BigQuery pricing](https://cloud.google.com/bigquery/pricing) in
the BigQuery documentation.

Open models that you deploy to Agent Platform are charged per
machine-hour. This means billing starts as soon as the endpoint is fully set
up, and continues until you un-deploy it.
For more information about Agent Platform pricing, see the
[Agent Platform pricing](https://cloud.google.com/vertex-ai/pricing#prediction-prices)
page.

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

## Create the remote model

Create a remote model that represents a hosted Agent Platform
model:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following statement:

```
CREATE OR REPLACE MODEL `bqml_tutorial.gemma_model`
  REMOTE WITH CONNECTION DEFAULT
  OPTIONS (
    MODEL_GARDEN_MODEL_NAME = 'publishers/google/models/gemma3@gemma-3-270m-it',
    MACHINE_TYPE = 'g2-standard-12'
  );
```

The query takes up to 20 minutes to complete, after which the `gemma_model`
model appears in the `bqml_tutorial` dataset in the **Explorer** pane. Because
the query uses a `CREATE MODEL` statement to create a model, there are no query
results.

## Perform keyword extraction

Perform keyword extraction on [IMDB](https://www.imdb.com/) movie reviews by
using the remote model and the `AI.GENERATE_TEXT` function:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, enter the following statement to perform keyword
   extraction on 10 movie reviews:

   ```
   SELECT
     *
   FROM
     AI.GENERATE_TEXT(
       MODEL `bqml_tutorial.gemma_model`,
       (
         SELECT
           'Extract the key words from the movie review below: ' || review
             AS prompt,
           *
         FROM
           `bigquery-public-data.imdb.reviews`
         LIMIT 10
       ),
       STRUCT(
         0.2 AS temperature,
         100 AS max_output_tokens));
   ```

   The output is similar to the following, with non-generated columns omitted
   for clarity:

   ```
   +----------------------------------------------+-------------------------+-----------------------------+-----+
   | result                                       | status                  | prompt                      | ... |
   +----------------------------------------------+-------------------------+-----------------------------+-----+
   | Here are some key words from the             |                         | Extract the key words from  |     |
   | movie review: * **Romance:**                 |                         | the movie review below:     |     |
   | "romantic tryst," "elope" * **Comedy:**      |                         | Linda Arvidson (as Jennie)  |     |
   | "Contrived Comedy" * **Burglary:**           |                         | and Harry Solter (as Frank) |     |
   | "burglar," "rob," "booty" * **Chase:**       |                         | are enjoying a romantic     |     |
   | "chases," "escape" * **Director:** "D.W.     |                         | tryst, when in walks her... |     |
   | Griffith" * **Actors:** "Linda Arvidson,"... |                         |                             |     |
   +----------------------------------------------+-------------------------+-----------------------------+-----+
   | Here are some key words from the             |                         | Extract the key words from  |     |
   | movie review: * **Elderbush Gilch:** The     |                         | the movie review below:     |     |
   | name of the movie being reviewed. *          |                         | This is the second addition |     |
   | **Disappointment:** The reviewer's           |                         | to Frank Baum's personally  |     |
   | overall feeling about the film. *            |                         | produced trilogy of Oz      |     |
   | **Dim-witted:** Describes the story          |                         | films. It's essentially ... |     |
   | line negatively. * **Moronic, sadistic,...   |                         |                             |     |
   +----------------------------------------------+-------------------------+-----------------------------+-----+
   ```

   The results include the following columns:

   - `result`: the generated text.
   - `status`: the API response status for the corresponding
     row. If the operation was successful, this value is empty.
   - `prompt`: the prompt that is used for the sentiment analysis.
   - All of the columns from the `bigquery-public-data.imdb.reviews` table.

## Perform sentiment analysis

Perform sentiment analysis on [IMDB](https://www.imdb.com/) movie reviews by
using the remote model and the `AI.GENERATE_TEXT` function:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, run the following statement to perform sentiment
   analysis on 10 movie reviews:

   ```
   SELECT
     *
   FROM
     AI.GENERATE_TEXT(
       MODEL `bqml_tutorial.gemma_model`,
       (
         SELECT
           'Analyze the sentiment of the following movie review and classify it as either POSITIVE or NEGATIVE. \nMovie Review: '
             || review AS prompt,
           *
         FROM
           `bigquery-public-data.imdb.reviews`
         LIMIT 10
       ),
       STRUCT(
         0.2 AS temperature,
         128 AS max_output_tokens));
   ```

   The output is similar to the following, with non-generated columns omitted
   for clarity:

   ```
   +-----------------------------+-------------------------+-----------------------------+-----+
   | result                      | status                  | prompt                      | ... |
   +-----------------------------+-------------------------+-----------------------------+-----+
   | **NEGATIVE**                |                         | Analyze the sentiment of    |     |
   |                             |                         | movie review and classify   |     |
   |                             |                         | it as either POSITIVE or    |     |
   |                             |                         | NEGATIVE. Movie Review:     |     |
   |                             |                         | Although Charlie Chaplin    |     |
   |                             |                         | made some great short       |     |
   |                             |                         | comedies in the late...     |     |
   +-----------------------------+-------------------------+-----------------------------+-----+
   | **NEGATIVE**                |                         | Analyze the sentiment of    |     |
   |                             |                         | movie review and classify   |     |
   |                             |                         | it as either POSITIVE or    |     |
   |                             |                         | NEGATIVE. Movie Review:     |     |
   |                             |                         | Opulent sets and sumptuous  |     |
   |                             |                         | costumes well photographed  |     |
   |                             |                         | by Theodor Sparkuhl, and... |     |
   +-----------------------------+-------------------------+-----------------------------+-----+
   ```

   The results include the same columns documented for
   [Perform keyword extraction](#perform_keyword_extraction).

## Undeploy model

If you choose not to [delete your project as recommended](#clean_up), you must
undeploy the Gemma model in Agent Platform to avoid
continued billing for it. BigQuery automatically undeploys the
model after a specified period of idleness (6.5 hours by default).
Alternatively, you can immediately undeploy the model by using the
[`ALTER MODEL` statement](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-alter-model),
as shown in the following example:

```
ALTER MODEL `bqml_tutorial.gemma_model`
SET OPTIONS (deploy_model = false);
```

For more information, see
[Automatic or immediate open model undeployment](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open#managed-model-undeployment).

## Clean up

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

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
