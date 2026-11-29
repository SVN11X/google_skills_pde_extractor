# Introduction to BigQuery Data Frames Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/use-bigquery-dataframes

- On this page
- [BigQuery DataFrames benefits](#benefits)
- [Licensing](#licensing)
- [Quotas and limits](#quotas_and_limits)
- [Pricing](#pricing)
- [Use cases](#use_cases)
- [Code samples and reference documentation](#code_samples_and_reference)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [BigQuery DataFrames benefits](#benefits)
- [Licensing](#licensing)
- [Quotas and limits](#quotas_and_limits)
- [Pricing](#pricing)
- [Use cases](#use_cases)
- [Code samples and reference documentation](#code_samples_and_reference)
- [What's next](#whats_next)

# Introduction to BigQuery DataFrames Stay organized with collections Save and categorize content based on your preferences.

The open-source BigQuery DataFrames library lets you process terabytes of data
and train AI and machine learning (ML) models using familiar Python APIs. You
can use pandas and scikit-learn APIs to build data pipelines and analyze massive
datasets directly in BigQuery without moving data to your client
machine.

**Note:** There are breaking changes to some default parameters in
BigQuery DataFrames version 2.0. To learn about these changes and how to
migrate to version 2.0, see [Migrate to BigQuery DataFrames
2.0](/bigquery/docs/migrate-dataframes).

## BigQuery DataFrames benefits

BigQuery DataFrames does the following:

- Offers more than 750 pandas and scikit-learn APIs implemented through
  SQL conversion to BigQuery and
  BigQuery ML APIs.
- Defers the execution of queries for enhanced performance.
- Extends data transformations with user-defined Python functions to let
  you process data in Google Cloud. These functions are
  automatically deployed as BigQuery
  [remote functions](/bigquery/docs/remote-functions).
- Integrates with Gemini Enterprise Agent Platform to let you use Gemini models
  for text generation.

## Licensing

BigQuery DataFrames is distributed with the
[Apache-2.0 license](https://github.com/googleapis/python-bigquery-dataframes/blob/main/LICENSE).

BigQuery DataFrames also contains code derived from the following
third-party packages:

- [Ibis](https://ibis-project.org/)
- [pandas](https://pandas.pydata.org/)
- [Python](https://www.python.org/)
- [scikit-learn](https://scikit-learn.org/)
- [XGBoost](https://xgboost.readthedocs.io/en/stable/)

For details, see the
[`third_party/bigframes_vendored`](https://github.com/googleapis/python-bigquery-dataframes/tree/main/third_party/bigframes_vendored)
directory in the BigQuery DataFrames GitHub repository.

## Quotas and limits

- [BigQuery quotas](/bigquery/quotas) apply to
  BigQuery DataFrames, including hardware, software, and network
  components.
- A subset of pandas and scikit-learn APIs are supported. For more
  information, see
  [Supported pandas APIs](https://dataframes.bigquery.dev/supported_pandas_apis.html).
- You must explicitly clean up any automatically created Cloud Run functions
  functions as part of session cleanup. For more information, see
  [Supported pandas APIs](https://dataframes.bigquery.dev/supported_pandas_apis.html).

## Pricing

- BigQuery DataFrames is a set of open source Python libraries
  available for download at no extra cost.
- BigQuery DataFrames uses BigQuery,
  Cloud Run functions, Agent Platform, and other
  Google Cloud services, which incur their own costs.
- During regular usage, BigQuery DataFrames stores temporary data,
  such as intermediate results, in BigQuery tables. These
  tables persist for seven days by default, and you are charged for the data
  stored in them. The tables are created in the `_anonymous_` dataset
  in the Google Cloud project you specify in the
  [`bf.options.bigquery.project` option](https://dataframes.bigquery.dev/reference/api/bigframes._config.BigQueryOptions.html).

## Use cases

If you're familiar with pandas, you can use BigQuery DataFrames to work
with BigQuery data with minimal changes to your code. For example,
you can use familiar pandas methods to analyze data from a
BigQuery table:

```
import bigframes.pandas as bpd

# Load data from BigQuery
query_or_table = "bigquery-public-data.ml_datasets.penguins"
bq_df = bpd.read_gbq(query_or_table)

# Inspect one of the columns (or series) of the DataFrame:
bq_df["body_mass_g"]

# Compute the mean of this series:
average_body_mass = bq_df["body_mass_g"].mean()
print(f"average_body_mass: {average_body_mass}")

# Find the heaviest species using the groupby operation to calculate the
# mean body_mass_g:
(
    bq_df["body_mass_g"]
    .groupby(by=bq_df["species"])
    .mean()
    .sort_values(ascending=False)
    .head(10)
)
```

You can use BigQuery DataFrames for the following analytics and machine
learning use cases:

- [Machine learning and AI](/bigquery/docs/dataframes-ml-ai)
- [Customize Python functions](/bigquery/docs/dataframes-custom-python-functions)
- [Visualize graphs using BigQuery DataFrames](/bigquery/docs/dataframes-visualizations)
- [Use BigQuery DataFrames in dbt](/bigquery/docs/dataframes-dbt)
- [Use the BigQuery JupyterLab plugin](/bigquery/docs/jupyterlab-plugin)

## Code samples and reference documentation

Explore code samples, notebooks, and reference documentation for
BigQuery DataFrames:

- [BigQuery DataFrames sample notebooks on GitHub](https://github.com/google/bigframes/tree/main/notebooks)
- [BigQuery DataFrames API reference](https://dataframes.bigquery.dev/reference/index.html)
  (including [`bigframes.pandas`](https://dataframes.bigquery.dev/reference/api/bigframes.pandas.html)
  and [`bigframes.bigquery.ai`](https://dataframes.bigquery.dev/reference/api/bigframes.bigquery.ai.html))
- [BigQuery DataFrames Cloud client library reference](/python/docs/reference/bigframes/latest)
- [BigQuery Python libraries overview](/bigquery/docs/python-libraries)
- [BigQuery DataFrames source code repository on GitHub](https://github.com/google/bigframes)
  and [package on PyPI](https://pypi.org/project/bigframes/)

## What's next

- Try the
  [BigQuery DataFrames quickstart](/bigquery/docs/dataframes-quickstart).
- [Install and configure BigQuery DataFrames](/bigquery/docs/install-dataframes).
- Learn how to
  [manipulate data](/bigquery/docs/dataframes-data-manipulation) and
  [work with the data type system](/bigquery/docs/dataframes-data-types).
- Learn how to
  [manage sessions and I/O](/bigquery/docs/dataframes-sessions-io).
- Learn how to
  [optimize performance](/bigquery/docs/dataframes-performance).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
