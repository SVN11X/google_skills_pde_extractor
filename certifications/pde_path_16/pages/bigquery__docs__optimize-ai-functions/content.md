# Optimize AI function costs with model distillation Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/optimize-ai-functions

- On this page
- [How optimized mode works](#how-it-works)
- [Limitations](#limitations)
- [Before you begin](#before_you_begin)
- [Choose an embedding model](#choose-embedding)
- [Generate embeddings](#generate-embeddings)
  - [Autonomous embedding generation](#embedding-generation)
  - [Manual column specification](#manual-columns)
- [Monitor query optimization](#monitor-optimization)
- [Troubleshoot](#troubleshoot)
  - [Data size is too small](#data-size-too-small)
  - [Few or no samples in some classes](#few-samples-in-classes)
  - [Embeddings have inconsistent dimensions](#inconsistent-embedding-dimensions)
  - [Prompt complexity is too high](#prompt-complexity-too-high)
  - [Unexpected number of rows processed by the LLM](#unexpected-rows-processed-llm)
  - [Autonomous embedding column not detected](#autonomous-embedding-not-detected)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [How optimized mode works](#how-it-works)
- [Limitations](#limitations)
- [Before you begin](#before_you_begin)
- [Choose an embedding model](#choose-embedding)
- [Generate embeddings](#generate-embeddings)
  - [Autonomous embedding generation](#embedding-generation)
  - [Manual column specification](#manual-columns)
- [Monitor query optimization](#monitor-optimization)
- [Troubleshoot](#troubleshoot)
  - [Data size is too small](#data-size-too-small)
  - [Few or no samples in some classes](#few-samples-in-classes)
  - [Embeddings have inconsistent dimensions](#inconsistent-embedding-dimensions)
  - [Prompt complexity is too high](#prompt-complexity-too-high)
  - [Unexpected number of rows processed by the LLM](#unexpected-rows-processed-llm)
  - [Autonomous embedding column not detected](#autonomous-embedding-not-detected)
- [What's next](#whats_next)

# Optimize AI function costs with model distillation Stay organized with collections Save and categorize content based on your preferences.

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** For support during the preview, contact
[bqml-feedback@google.com](mailto:bqml-feedback@google.com).

This document describes how to use the optimized mode for [managed AI
functions](/bigquery/docs/generative-ai-overview#managed_ai_functions) in BigQuery. You can use optimized mode to process
large-scale datasets containing thousands, or even billions, of rows with
significantly reduced large language model (LLM) token consumption and query
latency compared to standard per-row LLM inference. This optimization only
applies to the `AI.IF` and `AI.CLASSIFY` functions.

If you want to set a limit on your total token consumption to prevent
budget overruns, rather than optimizing the token efficiency of your queries,
see [Control costs with token quotas](/bigquery/docs/control-genai-costs) instead.

To better understand your token consumption, you can [view the number of tokens
used by a query](/bigquery/docs/generative-ai-overview#token_usage) in the
Google Cloud console. To estimate this usage before you run a query, use the
[`AI.COUNT_TOKENS` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-count-tokens).

The following example demonstrates how to use the [`AI.IF` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-if)
with the optimized mode to identify news articles about natural disasters, using `text-embedding-005`
as the embedding model:

```
SELECT
  title,
  body,
  AI.IF(
    ('The following news story is about a natural disaster: ', body),
    embeddings => AI.EMBED(body, endpoint => 'text-embedding-005', task_type => 'CLASSIFICATION').result,
    -- Optional, 'MINIMIZE_COST' is the default when embeddings are provided.
    optimization_mode => 'MINIMIZE_COST'
   ) AS is_natural_disaster
FROM
  `bigquery-public-data.bbc_news.fulltext`;
```

The `optimization_mode => 'MINIMIZE_COST'` argument enables the optimized
mode. This is the default setting when embeddings are provided, so you can omit
this argument.

For this example, embeddings are generated on-the-fly. In practice, we
recommend that you [materialize embeddings](#generate-embeddings) so that they
can be reused.

## How optimized mode works

The managed AI functions, [`AI.IF`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-if) and [`AI.CLASSIFY`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-classify), typically call a
remote LLM for every row in your dataset. When you use optimized mode,
BigQuery automatically trains a lightweight, distilled model
during query execution.

The process works as follows:

- **Sampling and labeling**: BigQuery selects a small
  representative sample of your data and calls Gemini to provide
  labels.
- **Distilled model training**: a local distilled model is trained just-in-time
  using the LLM labels and data embeddings as features.
- **Quality check**: BigQuery evaluates the distilled model's
  accuracy against the LLM's results. By default, if the distilled model fails
  to meet the required quality threshold, the query fails with an error
  explaining why the model was discarded. If the model is of acceptable
  quality, BigQuery might still fall back to the remote LLM for
  specific rows to maintain consistent quality, or for rows lacking valid
  embeddings.
- **Inference**: the distilled model processes the majority of the rows,
  significantly reducing the number of Gemini calls.

## Limitations

The optimized mode has the following limitations:

- **Minimum row count**: the input to the AI function must contain
  approximately 3,000 rows to ensure enough data for model training.
- **Function support**: only `AI.IF` and `AI.CLASSIFY` functions support
  optimized mode; however, when using optimized mode with `AI.CLASSIFY`, queries can fail if distilled model quality is insufficient.
- **Error ratio**: The `max_error_ratio` argument isn't supported in
  optimized mode.

## Before you begin

To get the permissions that you need to run managed AI functions in BigQuery, see [Set permissions for generative AI functions that call Gemini Enterprise Agent Platform LLMs](/bigquery/docs/permissions-for-ai-functions).

## Choose an embedding model

To use optimized mode, you must compute
[embeddings](/bigquery/docs/vector-search-intro) for your data and provide them
to the AI function. For input
columns to have associated embeddings, all rows must have consistent embedding
dimensions and be generated by the same embedding model.

For best cost-quality and scalability, we recommend computing embeddings for
your data using an embedding model, such as
[`text-embedding-005` or the Gemini embeddings](/vertex-ai/generative-ai/docs/model-reference/text-embeddings-api)
for English or multilingual tasks. For multimodal data (text and images), we
recommend using a multimodal embedding model such as,
[Gemini Embedding 2 (`gemini-embedding-2`)](/gemini-enterprise-agent-platform/models/gemini/embedding-2).

## Generate embeddings

You can compute embeddings for your data using autonomous generation managed by
BigQuery, or by manually creating the embedding columns.
The following sections describe how to use both approaches with the
`AI.CLASSIFY` and `AI.IF` functions.

### Autonomous embedding generation

If you use [autonomous embedding generation](/bigquery/docs/autonomous-embedding-generation),
BigQuery automatically uses the embeddings when `AI.IF` or
`AI.CLASSIFY` are called. This is the recommended approach, but is limited to
one embedding column per table.

The following example creates a table with an autonomously generated embedding
column, using `text-embedding-005` as the embedding model, then uses the
`AI.CLASSIFY` function to categorize the data:

```
-- Create a table with an autonomously generated embedding column
CREATE TABLE my_dataset.bbc_news (
  title STRING,
  body STRING,
  body_embedding STRUCT<result ARRAY<FLOAT64>, status STRING>
    GENERATED ALWAYS AS (
      AI.EMBED(
        body,
        connection_id => '<my_connection_id>',
        task_type => 'CLASSIFICATION',
        endpoint => 'text-embedding-005')
    ) STORED
    OPTIONS(asynchronous = TRUE)
);

-- Insert data into the table
INSERT INTO my_dataset.bbc_news (title, body)
SELECT title, body FROM `bigquery-public-data.bbc_news.fulltext`;

-- Run the optimized query.
-- Wait for the background job to finish generating embeddings before running.
SELECT
  title,
  body,
  AI.CLASSIFY(
    body,
    categories => ['tech', 'sport', 'business', 'other']
  ) AS category
FROM
  my_dataset.bbc_news;
```

### Manual column specification

If you have an existing embedding column, specify it in the `embeddings`
argument of `AI.IF` or `AI.CLASSIFY`. You can generate this using the
[`AI.EMBED` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-embed).

The following example demonstrates how to create a table with an embedding
column, using `text-embedding-005` as the embedding model, and then use that
column in an `AI.CLASSIFY` query:

```
-- Create a table with an embedding column
CREATE TABLE my_dataset.bbc_news AS
SELECT
  title,
  body,
  AI.EMBED(
    body,
    endpoint => 'text-embedding-005',
    task_type => 'CLASSIFICATION'
  ).result AS body_embedding
FROM
  `bigquery-public-data.bbc_news.fulltext`;

-- Run the optimized query
SELECT
  title,
  body,
  AI.CLASSIFY(
    body,
    categories => ['tech', 'sport', 'business', 'other'],
    embeddings => body_embedding,
  ) AS category
FROM
  my_dataset.bbc_news;
```

If your prompt references multiple columns, provide a list of column names and
their corresponding embeddings in the `embeddings` argument. For example:
`embeddings => [('body', body_embedding), ('title', title_embedding)]`.

## Monitor query optimization

To verify how many rows were optimized during your query execution, you can view
the execution statistics in the Google Cloud console or through the API:

[Console](#console)  [API](#api)

To view how many rows were optimized and to see system messages about the
optimization status, do the following:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the navigation menu, click **Jobs explorer**.
3. Click the job ID to view the **Job details** pane.
4. Click the **Job information** tab and view the metrics and status in the
   **Gen AI function optimizations** field.

Check the `FunctionGenAiCostOptimizationStats` in the `GenAIFunctionStats`
object of the job metadata. This object includes the number of rows inferred
through the optimized workflow and system-generated messages providing
insights into the optimization state.

## Troubleshoot

The following sections explain how to diagnose and resolve common issues with
using optimized mode.

### Data size is too small

**Issue**: Insufficient data for model training. You might see an error message:
`Fail to apply cost optimizations because the number of rows to process is too
small.`

**Solution**: Increase the size of your input to at least the number of rows
shown in the error message, and verify that valid embeddings have been properly
generated for all rows.

### Few or no samples in some classes

**Issue**: Insufficient number of samples for certain categories or cases during
the sampling phase, which prevents model training.

- For the `AI.CLASSIFY` function, you might see an error message: `Failed to
  apply cost optimizations because the random training sample did not contain
  enough examples of all categories.`
- For the `AI.IF` function, you might see an error message: `Failed to apply
  cost optimizations because the random training sample did not include
  enough examples of both true/false cases.`

**Solution**:

- For `AI.CLASSIFY`:
  - Remove rare or empty categories from the `AI.CLASSIFY` function call.
  - Group rare categories into a broader one to increase the sample size.
    You can use an `OTHER` category to group items not covered by more
    specific categories. However, don't add `OTHER` if your list of
    categories is already complete, as this term is ambiguous and might
    cause confusion.
- For `AI.IF`: update the prompt's filter condition so that both `true` and
  `false` cases are well represented in the input rows. A condition that
  matches almost all rows, or almost no rows, can cause this error.

### Embeddings have inconsistent dimensions

**Issue**: Inconsistencies between embedding dimensions across rows. You
might see an error message: `Failed to apply cost optimizations because the
embeddings have inconsistent dimensions.`

**Solution**: Verify that all embeddings are generated by the same model and
have the same embedding vector length. You can use a SQL query similar to the
following to check that the embeddings in a column have the same length:

```
SELECT ARRAY_LENGTH(body_embedding.result), COUNT(*)
FROM `PROJECT_ID.DATASET.TABLE_NAME`
GROUP BY 1;
```

### Prompt complexity is too high

**Issue**: The distilled model cannot achieve a high accuracy threshold. You
might see one of the following error messages:

- `Fail to apply cost optimizations because the distilled model does not
  approximate LLM behavior well enough for some categories.`
- `Fail to apply cost optimization because the prompt complexity is too
  high.`

**Solution**:

- If the error message lists categories with low F1 scores, focus on those
  categories first. Refine their names and descriptions so that they're
  clearly distinguished from the other categories.
- Use a set of categories that form a partition. Ensure that the categories
  have minimal overlap and cover all possible inputs.

  - Avoid overlapping categories where an input might belong to multiple
    categories simultaneously. For example, avoid categories like
    `['terrible', 'bad', 'okay', 'good', 'excellent']`.
  - Avoid gaps where no categories apply. For example, the list of
    categories `['bad', 'average']` doesn't cover a review expressing
    praise.
  - Provide category descriptions to guide the LLM to resolve ambiguity
    between categories. For example:

    ```
    AI.CLASSIFY(
      review,
      categories => [
        ('terrible', 'Review where customer was not happy and the message indicates they will never try this product again'),
        ('bad', 'Review where customer was not happy but suggested improvements to the product'),
        ('okay', 'Review where customer was neutral about the product. Short reviews qualify for this category'),
        ('good', 'Review where customers were happy using this product but had minor critiques'),
        ('excellent', 'Review where customers were very happy using this product and will recommend others to try it too')],
      embeddings => review_embeddings)
    ```
- Try more advanced embedding models like `text-embedding-005` or
  `gemini-embedding-2`.
- Contact [bqml-feedback@google.com](mailto:bqml-feedback@google.com) for
  additional debugging assistance.

### Unexpected number of rows processed by the LLM

**Issue**: Query execution statistics show that an unexpectedly high number of
rows were processed by the remote LLM instead of the distilled model. This might
be due to the following reasons:

- The distilled model was trained successfully, but some rows had missing
  embeddings. These rows are processed by the remote LLM.
- The distilled model was not able to be applied for each row and had to fall
  back to the remote LLM to maintain consistent quality.

**Solution**: Verify that embeddings are properly generated and valid for all
rows in your data. If the issue persists, contact
[bqml-feedback@google.com](mailto:bqml-feedback@google.com) for debugging.

### Autonomous embedding column not detected

**Issue**: BigQuery can't detect an autonomous embedding
column. This might occur if your script uses a temporary table, and the
reference to the original table is lost.

**Solution**: Use the `embeddings` parameter to explicitly pass an autonomous
embedding column—for example, `embeddings => content_embedding.result`—which
triggers cost optimization.

## What's next

- Learn more about [generative AI in BigQuery](/bigquery/docs/generative-ai-overview#managed_ai_functions).
- Learn more about [controlling generative AI costs with daily quotas in BigQuery](/bigquery/docs/control-genai-costs).
- Refer to the [`AI.IF` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-if) documentation.
- Refer to the [`AI.CLASSIFY` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-classify) documentation.

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
