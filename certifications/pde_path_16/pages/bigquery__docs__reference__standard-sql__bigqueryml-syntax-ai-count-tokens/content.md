# The AI. COUNT_ TOKENS function Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-count-tokens

- On this page
- [Syntax](#syntax)
  - [Arguments](#arguments)
- [Output](#output)
- [Examples](#examples)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Reference](https://docs.cloud.google.com/bigquery/quotas)

Was this helpful?


- On this page
- [Syntax](#syntax)
  - [Arguments](#arguments)
- [Output](#output)
- [Examples](#examples)
- [What's next](#whats_next)

# The AI.COUNT\_TOKENS function Stay organized with collections Save and categorize content based on your preferences.

This document describes the `AI.COUNT_TOKENS` function, which estimates the
token count of text input that you provide.

```
# The result is approximately 11.
SELECT
  AI.COUNT_TOKENS("Token count isn't always equal to word count.").result AS num_tokens;
```

Tokens are units of text that a generative AI model uses to
process input. You can use the token count of a prompt to help you estimate
the cost of calling AI functions with that prompt.
Token counting happens in
BigQuery. This function doesn't incur
charges in Vertex AI.

The `AI.COUNT_TOKENS`
function estimates the input token count. The number of thinking or output
tokens isn't included in the result. To see the actual number of each type
of token processed by a query,
[view your token counts](/bigquery/docs/generative-ai-overview#token_usage)
in the **Job information** tab of the **Query results** pane.

## Syntax

```
AI.COUNT_TOKENS(
  INPUT,
  [, endpoint => ENDPOINT ]
)
```

### Arguments

`AI.COUNT_TOKENS` takes the following arguments:

- `INPUT`: a `STRING` value that contains the
  input text prompt for which to count tokens.
- `ENDPOINT`: a `STRING` literal that specifies the name
  of the generative AI model to use for tokenization rules. If you don't provide
  an endpoint, then the default model used by the
  [`AI.GENERATE` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate)
  is used.

## Output

`AI.COUNT_TOKENS` returns a `STRUCT` value that contains the following fields:

- `result`: An `INT64` value that contains the total token count for the input.
  This value is `NULL` if the input is `NULL` or an API error occurred.
- `full_response`: A `JSON` value that provides the modality and
  token count of the input. This value is `NULL` if the input is `NULL` or an
  API error occurred.

## Examples

The following example counts tokens in sample reviews from the
`bigquery-public-data.imdb.reviews` table:

```
SELECT
  review,
  AI.COUNT_TOKENS(review).*
FROM
  `bigquery-public-data.imdb.reviews`
LIMIT 2;
```

The result is similar to the following:

```
+----------------------------------------+--------+---------------------------------------------+
| review                                 | result | full_response                               |
+----------------------------------------+--------+---------------------------------------------+
| I think the manuscript of the movie... | 180    | {"promptTokensDetails":[{"modality":"TEXT", |
|                                        |        | "tokenCount":180}],"totalTokens":180}       |
| Or that's what the filmmakers would... | 246    | {"promptTokensDetails":[{"modality":"TEXT", |
|                                        |        | "tokenCount":246}],"totalTokens":246}       |
+----------------------------------------+--------+---------------------------------------------+
```

## What's next

- Learn more about
  [generative AI functions](/bigquery/docs/generative-ai-overview).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
