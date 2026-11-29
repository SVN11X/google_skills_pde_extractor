# Model inference overview Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/inference-overview

- On this page
- [Batch prediction](#prediction)
  - [Inference using BigQuery ML trained models](#bqml-models)
  - [Inference using imported models](#inference_using_imported_models)
  - [Inference using remote models](#inference_using_remote_models)
  - [Batch inference with BigQuery models in Agent Platform](#batch_bqml_vertex)
- [Online prediction](#online_prediction)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Batch prediction](#prediction)
  - [Inference using BigQuery ML trained models](#bqml-models)
  - [Inference using imported models](#inference_using_imported_models)
  - [Inference using remote models](#inference_using_remote_models)
  - [Batch inference with BigQuery models in Agent Platform](#batch_bqml_vertex)
- [Online prediction](#online_prediction)
- [What's next](#whats_next)

# Model inference overview Stay organized with collections Save and categorize content based on your preferences.

This document describes the types of batch inference that BigQuery ML
supports, which include:

- [Batch prediction](#prediction)
- [Online prediction](#online_prediction)

Machine learning inference is the process of running data points into
a machine learning model to calculate an output such as a single numerical
score. This process is also referred to as "operationalizing a machine learning
model" or "putting a machine learning model into production."

## Batch prediction

The following sections describe the available ways of performing prediction in
BigQuery ML.

### Inference using BigQuery ML trained models

*Prediction* in BigQuery ML is used not only for supervised learning models, but
also unsupervised learning models.

BigQuery ML supports prediction functionalities through the
[`ML.PREDICT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict),
with the following models:

| Model Category | Model Types | What `ML.PREDICT` does |
| --- | --- | --- |
| Supervised Learning | [Linear & logistic regression](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-glm)   [Boosted trees](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-boosted-tree)   [Random forest](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-random-forest)   [Deep Neural Networks](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-dnn-models)   [Wide-and-Deep](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-wnd-models)   [AutoML Tables](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-automl) | Predict the label, either a numerical value for regression tasks or a categorical value for classification tasks. |
| Unsupervised Learning | [K-means](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-kmeans) | Assign the cluster to the entity. |
| [PCA](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-pca) | Apply dimensionality reduction to the entity by transforming it into the space spanned by the eigenvectors. |
| [Autoencoder](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-autoencoder) | Transform the entity into the embedded space. |

### Inference using imported models

With this approach, you create and train a model outside of
BigQuery, import it by using the
[`CREATE MODEL` statement](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create),
and then run inference on it by using the
[`ML.PREDICT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict).
All inference processing occurs in BigQuery, using data from
BigQuery. Imported models can perform supervised or
unsupervised learning.

BigQuery ML supports the following
types of imported models:

- [Open Neural Network Exchange (ONNX)](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-onnx) for models trained in PyTorch, scikit-learn, and other popular ML frameworks.
- [TensorFlow](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tensorflow)
- [TensorFlow Lite](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tflite)
- [XGBoost](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost)

Use this approach to make use of custom models developed with a range
of ML frameworks while taking advantage of BigQuery ML's
inference speed and colocation with data.

To learn more, try one of the following tutorials:

- [Make predictions with imported TensorFlow models](/bigquery/docs/making-predictions-with-imported-tensorflow-models)
- [Make predictions with scikit-learn models in ONNX format](/bigquery/docs/making-predictions-with-sklearn-models-in-onnx-format)
- [Make predictions with PyTorch models in ONNX format](/bigquery/docs/making-predictions-with-pytorch-models-in-onnx-format)

### Inference using remote models

With this approach, you can create a reference to a model
hosted in [Vertex AI Inference](/gemini-enterprise-agent-platform/machine-learning/predictions/get-predictions)
by using the
[`CREATE MODEL` statement](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model),
and then run inference on it by using the
[`ML.PREDICT` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict).
All inference processing occurs in Agent Platform, using data from
BigQuery. Remote models can perform supervised or
unsupervised learning.

Use this approach to run inference against large models that require the GPU
hardware support provided by Agent Platform. If most of your
models are hosted by Agent Platform, this also lets you run
inference against these models by using SQL, without having to manually build
data pipelines to take data to Agent Platform and bring prediction
results back to BigQuery.

For step-by-step instructions, see
[Make predictions with remote models on Agent Platform](/bigquery/docs/bigquery-ml-remote-model-tutorial).

### Batch inference with BigQuery models in Agent Platform

BigQuery ML has built-in support for batch prediction, without the
need to use Agent Platform. It is also possible to register a
BigQuery ML model to Model Registry in order to
perform batch prediction in Agent Platform using a
BigQuery table as input. However, this can only
be done by using the Agent Platform API and setting
[`InstanceConfig.instanceType`](/vertex-ai/docs/reference/rest/v1/projects.locations.batchPredictionJobs#instanceconfig)
to `object`.

## Online prediction

The built-in inference capability of BigQuery ML is optimized for
large-scale use cases, such as batch prediction. While BigQuery ML
delivers low latency inference results when handling small input data, you can
achieve faster online prediction through seamless integration with
[Gemini Enterprise Agent Platform](/bigquery/docs/managing-models-vertex).

You can [manage BigQuery ML models within the Gemini Enterprise Agent Platform environment](/bigquery/docs/managing-models-vertex),
which eliminates the need to export models from BigQuery ML before
deploying them as Gemini Enterprise Agent Platform endpoints. By managing models within
Gemini Enterprise Agent Platform, you get access to all of the Gemini Enterprise Agent Platform MLOps
capabilities, and also to features such as
[Vertex AI Feature Store](/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview).

Additionally, you have the flexibility to
[export BigQuery ML models](/bigquery/docs/exporting-models) to
Cloud Storage for availability on other model hosting platforms.

## What's next

- For more information about using Agent Platform models to
  generate text and embeddings, see
  [Generative AI overview](/bigquery/docs/generative-ai-overview).
- For more information about using Cloud AI APIs to perform AI tasks, see
  [AI application overview](/bigquery/docs/ai-application-overview).
- For more information about supported SQL statements and functions for
  different model types, see the following documents:

  - [End-to-end user journeys for generative AI models](/bigquery/docs/e2e-journey-genai)
  - [End-to-end user journeys for time series forecasting models](/bigquery/docs/e2e-journey-forecast)
  - [End-to-end user journeys for ML models](/bigquery/docs/e2e-journey)
  - [End-to-end user journeys for imported models](/bigquery/docs/e2e-journey-import)

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
