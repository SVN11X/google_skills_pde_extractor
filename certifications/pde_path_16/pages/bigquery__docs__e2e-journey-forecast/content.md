# End-to-end user journeys for time series forecasting models Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/e2e-journey-forecast

- On this page
- [Model creation user journeys](#model_creation_user_journeys)
- [Model use user journeys](#model_use_user_journeys)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Model creation user journeys](#model_creation_user_journeys)
- [Model use user journeys](#model_use_user_journeys)

# End-to-end user journeys for time series forecasting models Stay organized with collections Save and categorize content based on your preferences.

This document describes the user journeys for BigQuery ML
time series forecasting models, including the statements and functions that
you can use to work with time series forecasting models.
BigQuery ML offers the following types of time series
forecasting models:

- [`ARIMA_PLUS` univariate models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series)
- [`ARIMA_PLUS_XREG` multivariate models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series)
- [TimesFM univariate model](/bigquery/docs/timesfm-model)

## Model creation user journeys

The following table describes the statements and functions you can use to create
time series forecasting models:

| Model type | Model creation | [Feature preprocessing](/bigquery/docs/preprocess-overview) | [Hyperparameter tuning](/bigquery/docs/hp-tuning-overview) | [Model weights](/bigquery/docs/weights-overview) | Tutorials |
| --- | --- | --- | --- | --- | --- |
| `ARIMA_PLUS` | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series) | [Automatic preprocessing](/bigquery/docs/auto-preprocessing) | [auto.ARIMA1](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series#auto_arima) automatic tuning | [`ML.ARIMA_COEFFICIENTS`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-arima-coefficients) | - [Forecast a single time series](/bigquery/docs/arima-single-time-series-forecasting-tutorial) - [Forecast multiple time series](/bigquery/docs/arima-multiple-time-series-forecasting-tutorial) - [Forecast millions of time series](/bigquery/docs/arima-speed-up-tutorial) - [Use custom holidays](/bigquery/docs/time-series-forecasting-holidays-tutorial) - [Limit forecasted values](/bigquery/docs/arima-time-series-forecasting-with-limits-tutorial) - [Perform hierarchical time series forecasting](/bigquery/docs/arima-time-series-forecasting-with-hierarchical-time-series) - [Perform anomaly detection with a multivariate time-series forecasting model](/bigquery/docs/time-series-anomaly-detection-tutorial) |
| `ARIMA_PLUS_XREG` | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series) | [Automatic preprocessing](/bigquery/docs/auto-preprocessing) | [auto.ARIMA1](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-multivariate-time-series#auto_arima) automatic tuning | [`ML.ARIMA_COEFFICIENTS`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-arima-coefficients) | - [Forecast a single time series](/bigquery/docs/arima-plus-xreg-single-time-series-forecasting-tutorial) - [Forecast multiple time series](/bigquery/docs/arima-plus-xreg-multiple-time-series-forecasting-tutorial) |
| TimesFM | N/A | N/A | N/A | N/A | [Forecast multiple time series](/bigquery/docs/timesfm-time-series-forecasting-tutorial) |

1The auto.ARIMA algorithm performs hyperparameter tuning for the
trend module. The entire modeling pipeline doesn't support hyperparameter
tuning. See the
[modeling pipeline](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series#modeling-pipeline) for more details.

## Model use user journeys

The following table describes the statements and functions you can use to
evaluate, explain, and get forecasts from time series forecasting models:

| Model type | [Evaluation](/bigquery/docs/evaluate-overview) | [Inference](/bigquery/docs/inference-overview) | [AI explanation](/bigquery/docs/xai-overview) |
| --- | --- | --- | --- |
| `ARIMA_PLUS` | [`ML.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate)1   [`ML.ARIMA_EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-arima-evaluate)   [`ML.HOLIDAY_INFO`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-holiday-info) | [`ML.FORECAST`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-forecast)   [`ML.DETECT_ANOMALIES`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-detect-anomalies) | [`ML.EXPLAIN_FORECAST`2](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-explain-forecast) |
| `ARIMA_PLUS_XREG` | [`ML.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate)1   [`ML.ARIMA_EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-arima-evaluate)   [`ML.HOLIDAY_INFO`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-holiday-info) | [`ML.FORECAST`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-forecast)   [`ML.DETECT_ANOMALIES`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-detect-anomalies) | [`ML.EXPLAIN_FORECAST`2](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-explain-forecast) |
| TimesFM | [`AI.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-evaluate) | [`AI.FORECAST`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-forecast) | N/A |

1You can input evaluation data to the `ML.EVALUATE` function
to compute forecasting metrics such as mean absolute percentage error (MAPE).
If you don't have evaluation data, you can use the
`ML.ARIMA_EVALUATE` function to output information about the
model like drift and variance.

2The `ML.EXPLAIN_FORECAST` function encompasses the
`ML.FORECAST` function because its output is a superset of the
results of `ML.FORECAST`.

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
