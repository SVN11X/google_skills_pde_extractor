# Scaling machine learning with BigQuery ML inference engine

Origen: https://cloud.google.com/blog/products/data-analytics/bigquery-ml-inference-engine-is-now-ga

Data Analytics

# Scaling machine learning with BigQuery ML inference engine

August 25, 2023

##### Bo Yang

Staff Software Engineer

##### Eric Schmidt

Product Manager

As enterprises race to extract value from structured, semi-structured, and unstructured data, they face a continuum of challenges related to data *gravity*, including data acquisition, data management and data governance. Simultaneously, these companies are also grappling with model *gravity* as they build and scale machine learning workflows for their predictive analytics needs.

Core data warehousing capabilities of BigQuery addresses the challenges of data gravity. Through [integrated machine learning](https://cloud.google.com/blog/products/data-analytics/how-to-use-bigquery-machine-learning) capabilities, BigQuery addresses model gravity challenges including feature engineering, model training, model evaluation, model serving, and scalable inference.

Today, we are announcing general availability (GA) for **BigQuery ML inference engine**, enabling users to run inference over custom models, remote models, and pretrained models within their machine learning workflow.

BigQuery ML inference engine provides a single API in to integrate with:

- Models trained via BigQuery ML
- Models imported into BigQuery ML, e.g., TensorFlow, XGBoost, ONNX
- Models deployed on [Vertex AI Endpoint](https://cloud.google.com/vertex-ai/docs/tabular-data/classification-regression/get-online-predictions), including models trained elsewhere, or trained on Vertex AI via [Custom Training](https://cloud.google.com/vertex-ai/docs/training/overview) or [AutoML](https://cloud.google.com/vertex-ai/docs/start/automl-users)
- Vertex AI pretrained models, e.g., [Vertex AI Vision](https://cloud.google.com/vertex-ai-vision), [Vertex AI Translation](https://cloud.google.com/distributed-cloud/hosted/docs/ga/gdch/application/ao-user/vertex-ai-translation), [Vertex AI Natural Language](https://cloud.google.com/natural-language), [Vertex AI foundational models](https://cloud.google.com/vertex-ai/docs/generative-ai/learn/models)

BigQuery ML inference engine eliminates integration complexity by enabling developers to bring their models directly to their BigQuery data, while also providing a secure and scalable mechanism to integrate and run inference over models managed remotely.

Let’s look at each of the integrations in more detail.

### Inference with models trained with BigQuery ML

BigQuery ML natively supports a variety of machine learning models, including [Linear Regression](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-glm), [DNN](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-dnn-models), [Boosted Tree Classification](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-boosted-tree), [K-Means](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-kmeans), [Principal Component Analysis](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-pca), [Matrix Factorization](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-matrix-factorization), and [Multivariate Time Series](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series). Through common SQL-based templates, BigQuery ML provides an intuitive programming model to easily create, train, and serve machine learning models.

In the example below, [CREATE MODEL](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create) is used to create linear regression models. Then, the [ML.PREDICT](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) function is used to run inference over the entire table, which could be a small data set or scale to petabytes in size.

CREATE MODEL
`mydataset.mymodel1`
OPTIONS
(model\_type='linear\_reg',
input\_label\_cols=['label'],
) AS
SELECT
label,
input\_column1
FROM
`mydataset.mytable`
Prediction
SELECT \*
FROM
ML.PREDICT(MODEL `mydataset.mymodel1`,
TABLE `mydataset.mytable`)

​x

1

```
CREATE MODEL
```

2

```
  `mydataset.mymodel1`
```

3

```
OPTIONS
```

4

```
  (model_type='linear_reg',
```

5

```
    input_label_cols=['label'],
```

6

```
  ) AS
```

7

```
SELECT
```

8

```
  label,
```

9

```
  input_column1
```

10

```
FROM
```

11

```
  `mydataset.mytable`
```

12

```
​
```

13

```
Prediction
```

14

```
SELECT *
```

15

```
FROM
```

16

```
  ML.PREDICT(MODEL `mydataset.mymodel1`,
```

17

```
 TABLE `mydataset.mytable`)
```

The example above demonstrates the simplicity and efficiency of building a machine learning model with BigQuery ML, eliminating the need of exporting data to train the model and providing integrated storage and serving of the model.

### Inference with models imported into BigQuery ML

Thousands of customers benefit from BigQuery ML native models; however, these same customers sometimes also have machine learning needs served by frameworks and model types not natively supported by BigQuery ML. Enterprises often have a variety of modeling frameworks, including Tensorflow, PyTorch, XGBoost, Caffe, and scikit-learn.

BigQuery ML inference engine now supports the ability to import and then run inference over models created outside of BigQuery ML, with support for [TensorFlow](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tensorflow), [TensorFlow Lite](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tflite), [XGBoost](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost), and [Open Neural Network Exchange](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-onnx) (ONNX) models. Models built with Pytorch, Caffe, scikit-learn, and many other frameworks can be converted to ONNX and served in BigQuery ML.

In the example below, the [CREATE MODEL](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-xgboost) for XGBoost is used to create a BigQuery ML model by importing an existing XGBoost model. Then the [ML.PREDICT](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) function is used to run inference over each model.

CREATE MODEL
project\_id.mydataset.mymodel
INPUT(f1 float64, f2 float64, f3 float64, f4 float64)
OUTPUT(predicted\_label float64)
OPTIONS (
MODEL\_TYPE = 'XGBOOST',
MODEL\_PATH = 'gs://bucket-name/xgboost-model/\*')
ML.PREDICT
SELECT
\*
FROM
ML.PREDICT(MODEL `project\_id.mydataset.mymodel`,
(
SELECT
\* FROM
TABLE `project\_id.mydataset.mytable`)

​x

1

```
CREATE MODEL
```

2

```
    project_id.mydataset.mymodel
```

3

```
      INPUT(f1 float64, f2 float64, f3 float64, f4 float64)
```

4

```
      OUTPUT(predicted_label float64)
```

5

```
  OPTIONS (
```

6

```
    MODEL_TYPE = 'XGBOOST',
```

7

```
    MODEL_PATH = 'gs://bucket-name/xgboost-model/*')
```

8

```
​
```

9

```
ML.PREDICT
```

10

```
SELECT
```

11

```
  *
```

12

```
FROM
```

13

```
  ML.PREDICT(MODEL `project_id.mydataset.mymodel`,
```

14

```
    (
```

15

```
    SELECT
```

16

```
      * FROM
```

17

```
        TABLE `project_id.mydataset.mytable`)
```

The template in the example above is similar for importing [TensorFlow](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tensorflow), [TensorFlow Lite](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-tflite), and [Open Neural Network Exchange](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-onnx) models. This enables developers to seamlessly integrate and run inference with existing models within their BigQuery ML workflow and eliminates the need to export data in order to run inference at scale.

### Inference with models managed in Vertex AI

While inference for native BigQuery ML models and imported models improve developer efficiency and reduce workflow complexity, there are clear use cases where inference from external models is more appropriate, including the need to serve large language models, models that require GPU/TPU acceleration, and workflows that require a single serving point.

BigQuery ML inference engine now supports the ability to run inference over remote models with initial support for models managed by [Vertex AI](https://cloud.google.com/vertex-ai/docs/model-registry/introduction).

The example below shows the [CREATE MODEL](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) for a remote connection to a model hosted as Vertex AI endpoint.

CREATE MODEL
project\_id.mydataset.mymodel
INPUT(f1 INT64, f2 FLOAT64, f3 STRING, f4 ARRAY<INT64>)
OUTPUT(out1 INT64, out2 INT64)
REMOTE WITH CONNECTION `myproject.us.test\_connection`
OPTIONS(ENDPOINT="https://us-central1-aiplatform.googleapis.com/v1/projects/myproject/locations/us-central1/endpoints/1234")
ML.PREDICT
SELECT
\*
FROM
ML.PREDICT(MODEL `project\_id.mydataset.mymodel`,
(
SELECT
\* FROM
TABLE `project\_id.mydataset.mytable`)

​x

1

```
CREATE MODEL
```

2

```
project_id.mydataset.mymodel
```

3

```
 INPUT(f1 INT64, f2 FLOAT64, f3 STRING, f4 ARRAY<INT64>)
```

4

```
 OUTPUT(out1 INT64, out2 INT64)
```

5

```
 REMOTE WITH CONNECTION `myproject.us.test_connection`
```

6

```
 OPTIONS(ENDPOINT="https://us-central1-aiplatform.googleapis.com/v1/projects/myproject/locations/us-central1/endpoints/1234")
```

7

```
​
```

8

```
ML.PREDICT
```

9

```
SELECT
```

10

```
  *
```

11

```
FROM
```

12

```
  ML.PREDICT(MODEL `project_id.mydataset.mymodel`,
```

13

```
    (
```

14

```
    SELECT
```

15

```
      * FROM
```

16

```
        TABLE `project_id.mydataset.mytable`)
```

BigQuery ML inference engine’s ability to integrate with remote models, managed by Vertex AI, provides a scalable and flexible serving environment as these endpoints can be configured for a wide range of model types, with options for pre-built containers, custom containers, and custom prediction routines.

It provides auto-retry logic for failed inference operations, enabling large-scale inference jobs to successfully complete while providing detailed error output for failed operations.

Additionally, native BigQuery ML-developed models can be automatically registered with [Vertex AI Model Registry](https://cloud.google.com/bigquery/docs/managing-models-vertex), providing support for local and remote inference.

### Inference with Vertex AI pretrained models

Today, in addition to describing how BigQuery ML inference engine takes remote model integration beyond Vertex AI endpoints, we are also announcing the availability of remote inference for Vertex AI pretrained APIs including [Vertex AI Vision](https://cloud.google.com/vertex-ai-vision), [Vertex AI Translation](https://cloud.google.com/distributed-cloud/hosted/docs/ga/gdch/application/ao-user/vertex-ai-translation), [Vertex AI Natural Language](https://cloud.google.com/natural-language).

The example below shows the [CREATE MODEL](https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) for a remote connection to a Vertex AI pretrained APIs.

CREATE MODEL
project\_id.mydataset.mymodel
REMOTE WITH CONNECTION `myproject.us.test\_connection`
OPTIONS(
REMOTE\_SERVICE\_TYPE = { 'CLOUD\_AI\_VISION\_V1' | 'CLOUD\_AI\_NATURAL\_LANGUAGE\_V1' | 'CLOUD\_AI\_TRANSLATE\_V3' } ]
)
Prediction
ML.ANNOTATE\_IMAGE(
MODEL `project\_id.mydataset.mymodel`,
TABLE object\_table,
STRUCT( ['feature\_name\_1', 'feature\_name\_2', ...] AS vision\_features )
)
ML.TRANSLATE(
MODEL `project\_id.mydataset.mymodel`,
TABLE bq\_table,
STRUCT('mode\_name' AS translate\_mode [, 'target\_language\_code' AS target\_language\_code ])
)
ML.UNDERSTAND\_TEXT(
MODEL `project\_id.mydataset.mymodel`,
TABLE bq\_table,
STRUCT('option\_name' AS nlu\_option)
)

​x

1

```
CREATE MODEL
```

2

```
project_id.mydataset.mymodel
```

3

```
 REMOTE WITH CONNECTION `myproject.us.test_connection`
```

4

```
OPTIONS(
```

5

```
REMOTE_SERVICE_TYPE = { 'CLOUD_AI_VISION_V1' | 'CLOUD_AI_NATURAL_LANGUAGE_V1' | 'CLOUD_AI_TRANSLATE_V3' } ]
```

6

```
)
```

7

```
​
```

8

```
Prediction
```

9

```
ML.ANNOTATE_IMAGE(
```

10

```
  MODEL `project_id.mydataset.mymodel`,
```

11

```
  TABLE object_table,
```

12

```
  STRUCT( ['feature_name_1', 'feature_name_2', ...] AS vision_features )
```

13

```
)
```

14

```
​
```

15

```
ML.TRANSLATE(
```

16

```
  MODEL `project_id.mydataset.mymodel`,
```

17

```
  TABLE bq_table,
```

18

```
  STRUCT('mode_name' AS translate_mode [, 'target_language_code' AS target_language_code ])
```

19

```
)
```

20

```
​
```

21

```
ML.UNDERSTAND_TEXT(
```

22

```
  MODEL `project_id.mydataset.mymodel`,
```

23

```
  TABLE bq_table,
```

24

```
  STRUCT('option_name' AS nlu_option)
```

25

```
)
```

### Get started

By expanding support to run inference on open-source and Vertex AI-hosted models, BigQuery ML inference engine makes it simple, easy, and cost-effective to integrate machine learning workflows within your BigQuery environment. Refer to the [documentation](https://cloud.google.com/bigquery-ml/docs/reference/standard-sql/inference-overview) to learn more about these new features.

If you’re attending [Google Cloud Next '23](https://cloud.withgoogle.com/next), join us for [Generative AI powered use cases for data engineers](https://cloud.withgoogle.com/next?session=ANA111&utm_source=copylink&utm_medium=social) (ANA111) and [Generative AI powered use cases for data engineers](https://cloud.withgoogle.com/next?session=ANA111&utm_source=copylink&utm_medium=social) (ANA211) breakout session to learn more about BigQuery ML and see live demos.

Posted in

- [Data Analytics](https://cloud.google.com/blog/products/data-analytics)
- [AI & Machine Learning](https://cloud.google.com/blog/products/ai-machine-learning)
- [Google Cloud Next](https://cloud.google.com/blog/topics/google-cloud-next)

##### Related articles

[Data Analytics

### What’s new with Google Data Cloud

By The Google Cloud Data Analytics, BI, and Database teams • 19-minute read](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)

[Data Analytics

### Grounding agents in one context graph connecting semantic models you already trust

By Maggy Hu • 5-minute read](https://cloud.google.com/blog/products/data-analytics/expanded-semantic-model-support-in-knowledge-catalog)

[Data Analytics

### Querying Databricks Apache Iceberg Tables with the borderless Lakehouse

By Pramod Niralakeri • 5-minute read](https://cloud.google.com/blog/products/data-analytics/querying-databricks-iceberg-tables-with-google-clouds-lakehouse)

[Data Analytics

### Securely connecting Gemini Enterprise to Snowflake data

By Pankaj Bajpai • 6-minute read](https://cloud.google.com/blog/products/data-analytics/bridge-gemini-enterprise-and-snowflake-with-google-adk)
