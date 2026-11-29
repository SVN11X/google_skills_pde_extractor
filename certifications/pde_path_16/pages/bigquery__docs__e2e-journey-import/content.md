# End-to-end user journeys for imported models Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/e2e-journey-import

- On this page
- [Imported model user journeys](#imported_model_user_journeys)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Imported model user journeys](#imported_model_user_journeys)

# End-to-end user journeys for imported models Stay organized with collections Save and categorize content based on your preferences.

This document describes the user journeys for ML models that are imported to
BigQuery ML from Cloud Storage, including the statements and
functions that you can use to work with imported models.
BigQuery ML offers the following types of imported models:

- [Open Neural Network Exchange (ONNX)](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-onnx)
- [TensorFlow](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tensorflow)
- [TensorFlow Lite](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tflite)
- [XGBoost](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost)

## Imported model user journeys

The following table describes the statements and functions you can use to create
and use imported models:

| Model types | Model creation | [Inference](/bigquery/docs/inference-overview) | Tutorials |
| --- | --- | --- | --- |
| TensorFlow | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tensorflow) | [`ML.PREDICT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) | [Make predictions with imported TensorFlow model](/bigquery/docs/making-predictions-with-imported-tensorflow-models) |
| TensorFlow Lite | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tflite) | [`ML.PREDICT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) | N/A |
| Open Neural Network Exchange (ONNX) | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-onnx) | [`ML.PREDICT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) | - [Make predictions with scikit-learn models in ONNX format](/bigquery/docs/making-predictions-with-sklearn-models-in-onnx-format) - [Make predictions PyTorch models in ONNX format](/bigquery/docs/making-predictions-with-pytorch-models-in-onnx-format) |
| XGBoost | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost) | [`ML.PREDICT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) | N/A |

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
