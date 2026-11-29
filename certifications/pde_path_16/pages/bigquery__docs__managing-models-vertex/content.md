# Manage BigQuery ML models in Gemini Enterprise Agent Platform Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/managing-models-vertex

- On this page
- [Before you begin](#before_you_begin)
- [Required permissions](#permissions)
- [Register models](#register_models)
  - [Register an existing BigQuery ML model to the Model Registry](#add-existing)
  - [Register multiple versions of BigQuery ML models](#register-new-bqml-model-version)
  - [Change the model ID of a registered BigQuery ML model](#change-existing)
  - [Location considerations](#considerations)
- [Deploy a model in Agent Platform](#deploy)
- [Delete BigQuery ML models from the Model Registry](#delete)
- [Limitations](#limitations)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Before you begin](#before_you_begin)
- [Required permissions](#permissions)
- [Register models](#register_models)
  - [Register an existing BigQuery ML model to the Model Registry](#add-existing)
  - [Register multiple versions of BigQuery ML models](#register-new-bqml-model-version)
  - [Change the model ID of a registered BigQuery ML model](#change-existing)
  - [Location considerations](#considerations)
- [Deploy a model in Agent Platform](#deploy)
- [Delete BigQuery ML models from the Model Registry](#delete)
- [Limitations](#limitations)

# Manage BigQuery ML models in Gemini Enterprise Agent Platform Stay organized with collections Save and categorize content based on your preferences.

You can register BigQuery ML models with
the Vertex AI Model Registry, in order to manage them alongside your
Gemini Enterprise Agent Platform models without needing to export them. When you register
models with Model Registry, you can version, evaluate,
and deploy the models for online prediction by using a single interface, and
without needing a serving container. If you aren't familiar with
Agent Platform and how it integrates with BigQuery ML,
see [Gemini Enterprise Agent Platform for BigQuery users](/gemini-enterprise-agent-platform/machine-learning/beginner/bqml).

To learn more about Agent Platform prediction, see
[Overview of getting predictions on Gemini Enterprise Agent Platform](/gemini-enterprise-agent-platform/machine-learning/predictions/overview).

**Note:** Although all model types can be registered, there are limitations on
deployment for certain model types. For more information, see
[Model deployment](/bigquery/docs/exporting-models#model-deployment).

To learn how to manage your BigQuery ML models from Vertex AI Model Registry,
see [Introduction to Vertex AI Model Registry](/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction).

## Before you begin

Enable the Agent Platform API, if it is not already enabled.

**Roles required to enable APIs**

To enable APIs, you need the `serviceusage.services.enable` permission. If you
created the project, then you likely already have this permission through the
Owner role (`roles/owner`). Otherwise, you can get this permission through the
Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
[Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

[Enable the API](https://console.cloud.google.com/apis/enableflow?apiid=aiplatform.googleapis.com)

## Required permissions

To get the permissions that
you need to register BigQuery ML models to the
Model Registry,
ask your administrator to grant you the
[Agent Platform Administrator](/iam/docs/roles-permissions/aiplatform#aiplatform.admin)  (`roles/aiplatform.admin`) IAM role on your project.
For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

You might also be able to get
the required permissions through [custom
roles](/iam/docs/creating-custom-roles) or other [predefined
roles](/iam/docs/roles-overview#predefined).

## Register models

When you create a BigQuery ML model, you can register the model
to the Model Registry in the following ways:

- In the Google Cloud console, select the model in the **Explorer** pane and then
  click **Register** on the **Registry** tab. ([Preview](https://cloud.google.com/products#product-launch-stages))
- Use the
  [`CREATE MODEL` statement](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create).
  In the `CREATE MODEL` statement, you can use the following options to
  register the model to the Model Registry:

  - `MODEL_REGISTRY`: register the model to the Model Registry.
  - `VERTEX_AI_MODEL_ID`: specify a model ID to use for the model in the
    Model Registry. The model ID is associated with your
    BigQuery ML model, and is visible from the
    Model Registry. Each BigQuery ML model
    can only be registered to one model ID in the
    Model Registry.
  - `VERTEX_AI_MODEL_VERSION_ALIASES`: specify one or more model version aliases,
    which you can use to streamline deployment, manage models, and enable
    [Vertex Explainable AI](/vertex-ai/docs/explainable-ai/overview)
    on models.

  If you set the `MODEL_REGISTRY` option when creating a model, the model is
  registered to the Model Registry, and automatically
  displays there once it has completed training in BigQuery ML.
  You can use the **Source** column in the **Model Registry** page of the
  Google Cloud console to see where a model is sourced from.

Once a BigQuery ML model is registered, you can use the following
Model Registry capabilities with your model:

- [Deploy the model to an endpoint](/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console)
- [Compare model versions](/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning)
- [Get predictions](/gemini-enterprise-agent-platform/machine-learning/predictions/get-predictions#get_inferences_from_custom_trained_models)
- [Monitor the model](/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)
- [View model evaluations](/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction)
- [Get feature-based explanations for the model](/vertex-ai/docs/explainable-ai/overview#feature-based)

All models created using BigQuery ML still display in the
BigQuery user interface, regardless of whether they are
registered to the Model Registry.

The following example shows how to create and register a k-means model:

```
CREATE OR REPLACE MODEL `mydataset.my_kmeans_model`
  MODEL_TYPE = 'KMEANS',
  MODEL_REGISTRY = 'VERTEX_AI',
  VERTEX_AI_MODEL_ID = 'customer_clustering';
```

### Register an existing BigQuery ML model to the Model Registry

If you don't register a model to Agent Platform when you create it,
you can use SQL, the bq command-line tool, or the BigQuery API to register it
afterwards.

The following examples show how to register an existing model:

[Console](#console)[SQL](#sql)[bq](#bq)[API](#api)

1. Go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the left pane, click explore **Explorer**:

   If you don't see the left pane, click last\_page **Expand left pane** to open the pane.
3. In the **Explorer** pane, click **Datasets** and then click a dataset
   that contains your model.
4. Click the **Models** tab, and then click the model that you want to register.
5. On the model details pane, select the **Registry** tab.
6. Click **Register**.
7. On the **Register model to Vertex model registry** pane, do one of the
   following:

   - Select **Register as a new model**. For **Model name**, type a model
     name.
   - Select **Register as a new version of an existing model**.

     1. For **Model name**, type a model name.
     2. Optional. If you want to use a version alias, select
        **Version alias** and then type a version alias name.
8. Click **Register**.

Use the
[`ALTER MODEL` statement](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-alter-model):

```
ALTER MODEL IF EXISTS mymodel SET OPTIONS (vertex_ai_model_id='my_vertex_ai_model_id');
```

Use the
[`bq update` command](/bigquery/docs/reference/bq-cli-reference#bq_update)
with the `--model` flag:

```
  bq update --model --vertex_ai_model_id 'my_vertex_ai_model_id' myproject:mydataset.mymodel
```

Use the [`models.patch` method](/bigquery/docs/reference/rest/v2/models/patch).
Pass in an [`Model` object](/bigquery/docs/reference/rest/v2/models#Model)
that contains a
[`trainingRuns` object](/bigquery/docs/reference/rest/v2/models#TrainingRun)
with a populated `vertexAiModelId` field:

```
{
  "trainingRuns": [
    {
      "vertexAiModelId": my_vertex_ai_model_id
    }
}
```

### Register multiple versions of BigQuery ML models

The first BigQuery ML model that you register under a given model
ID displays as version 1 of that model in the
Model Registry. You can register additional
BigQuery ML models as different versions of that registered model
by specifying the same Agent Platform model ID when you create or
alter those BigQuery ML models.

For example, you could create `model1` in BigQuery ML and register
it in Model Registry as `regression_model`. `model1`
displays as version 1 of `regression_model` in
Model Registry. If you then create `model2` in
BigQuery ML and register it in
Model Registry as `regression_model`, `model2`
displays as version 2 of `regression_model` in
Model Registry.

If you create or replace a BigQuery ML model and use a
BigQuery ML model name that is already associated with a model
in the Model Registry, the existing
Model Registry model version is deleted and replaced with
the new model. Building on the prior example, if you create or replace
`model2` in BigQuery ML by using the
`CREATE OR REPLACE MODEL` statement with the `MODEL_REGISTRY` and
`VERTEX_AI_MODEL_ID` options, version 2 of `regression_model` in the
Model Registry is replaced, and
Model Registry displays version 1 and version 3 of
`regression_model` model.

### Change the model ID of a registered BigQuery ML model

Once a BigQuery ML model is registered to the
Model Registry, you can't change the `VERTEX_AI_MODEL_ID`
value. To register the model with a new `VERTEX_AI_MODEL_ID`, use one of the
following options:

- [Delete the model](/bigquery/docs/deleting-models#delete_a_model)
  and recreate it, specifying a new value for the `VERTEX_AI_MODEL_ID` option.
  This approach incurs re-training costs.
- [Copy the model](/bigquery/docs/managing-models#copy_a_model),
  and then use the `ALTER MODEL` statement to register the
  new model with a new `VERTEX_AI_MODEL_ID` value.

### Location considerations

If you register a multi-region BigQuery ML model to
Model Registry, the model becomes a regional model
in Agent Platform. A BigQuery ML US multi-region model
is synced to Agent Platform (us-central1) and a
BigQuery ML multi-region EU model is synced to
Agent Platform (europe-west4). For single region models, there are no
changes.

For information about how to update model locations, see
[Choosing your location](/gemini-enterprise-agent-platform/machine-learning/general/locations#choosing_your_location).

## Deploy a model in Agent Platform

You can use a variety of methods to deploy a model to an endpoint in
Agent Platform. For more information, see
[Deploy a model to an endpoint](/gemini-enterprise-agent-platform/machine-learning/general/deployment).

## Delete BigQuery ML models from the Model Registry

To delete a BigQuery ML model from the
Model Registry, delete the model in
BigQuery ML. The model is automatically removed from the
Model Registry.

There are multiple ways you can delete a BigQuery ML model. For
more information, see [Delete models](/bigquery/docs/deleting-models).

If you want to delete a model in BigQuery ML that has been
registered in the Model Registry and deployed to an
endpoint, you must first use Model Registry to undeploy
the model. You can then return to BigQuery ML and delete the
model. For more information on how to undeploy a model, see
[Delete an endpoint](/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model).

## Limitations

- You can't register
  [remote models](/bigquery/docs/bqml-introduction#remote_models).
- The following models can be registered in
  Model Registry, but they can't be deployed in
  Agent Platform:

  - [Imported XGBoost models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost)
  - [`ARIMA_PLUS` models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series)
  - [`ARIMA_PLUS_XREG` models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series)

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
