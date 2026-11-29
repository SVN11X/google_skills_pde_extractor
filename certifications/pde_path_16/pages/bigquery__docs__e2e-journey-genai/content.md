# End-to-end user journeys for generative AI models Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/e2e-journey-genai

- On this page
- [Remote model user journeys](#remote_model_user_journeys)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Remote model user journeys](#remote_model_user_journeys)

# End-to-end user journeys for generative AI models Stay organized with collections Save and categorize content based on your preferences.

This document describes the user journeys for BigQuery ML
remote models, including the statements and functions that you can use to work
with remote models. BigQuery ML offers the following types of
remote models:

- [Fine-tuned Google Gemini models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-tuned)
- [Google, partner, and open models as a service](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model)
- [Google text embedding models as a service](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-embedding-maas)
- [Self-deployed open models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open)
- [Cloud AI services](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service)
- [Custom models deployed to Gemini Enterprise Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https)

## Remote model user journeys

The following table describes the statements and functions you can use to
create, evaluate, and generate data from remote models:

| Model category | Model type | Model creation | [Evaluation](/bigquery/docs/evaluate-overview) | [Inference](/bigquery/docs/inference-overview) | Tutorials |
| --- | --- | --- | --- | --- | --- |
| Generative AI remote models | Remote model over a Gemini text generation model1 | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) | [`ML.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate) | - [`AI.GENERATE_TEXT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-text) - [`AI.GENERATE_TABLE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-table) - [`AI.GENERATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate)2 - [`AI.GENERATE_BOOL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-bool)2 - [`AI.GENERATE_DOUBLE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-double)2 - [`AI.GENERATE_INT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-int)2 | - [Generate text using your data](/bigquery/docs/generate-text-tutorial) - [Generate structured data using your data](/bigquery/docs/generate-table) - [Generate text with Gemini and public data](/bigquery/docs/generate-text-tutorial-gemini) - [Handle quota errors by calling `ML.GENERATE_TEXT` iteratively](/bigquery/docs/iterate-generate-text-calls) - [Analyze images with a Gemini model](/bigquery/docs/image-analysis) - [Try model tuning using public data](/bigquery/docs/tune-evaluate) |
| Remote model over a partner text generation model | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) | [`ML.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate) | [`AI.GENERATE_TEXT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-text) | N/A |
| Remote model over an open text generation model3 | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open) | [`ML.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate) | [`AI.GENERATE_TEXT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-text) | [Generate text with Gemma and public data](/bigquery/docs/generate-text-tutorial-gemma) |
| Remote model over a Google embedding generation model | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-embedding-maas) | N/A | [`AI.GENERATE_EMBEDDING`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-embedding) | - [Generate text embeddings using your data](/bigquery/docs/generate-text-embedding) - [Generate image embeddings using your data](/bigquery/docs/generate-visual-content-embedding) - [Generate video embeddings using your data](/bigquery/docs/generate-video-embedding) - [Handle quota errors by calling `ML.GENERATE_EMBEDDING` iteratively](/bigquery/docs/iterate-generate-embedding-calls) - [Generate and search multimodal embeddings using public data](/bigquery/docs/generate-multimodal-embeddings) |
| Remote model over an open embedding generation model3 | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open) | N/A | [`AI.GENERATE_EMBEDDING`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate-embedding) | [Generate text embeddings by using an open model and the `AI.GENERATE_EMBEDDING` function](/bigquery/docs/generate-text-embedding-tutorial-open-models) |
| Cloud AI remote models | Remote model over the Cloud Vision API | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) | N/A | [`ML.ANNOTATE_IMAGE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-annotate-image) | [Annotate images](/bigquery/docs/annotate-image) |
| Remote model over the Cloud Translation API | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) | N/A | [`ML.TRANSLATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-translate) | [Translate text](/bigquery/docs/translate-text) |
| Remote model over the Cloud Natural Language API | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) | N/A | [`ML.UNDERSTAND_TEXT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-understand-text) | [Understand text](/bigquery/docs/understand-text) |
| Remote model over the Document AI API | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) | N/A | [`ML.PROCESS_DOCUMENT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-process-document) | - [Process documents](/bigquery/docs/process-document) - [Parse PDFs in a RAG pipeline](/bigquery/docs/rag-pipeline-pdf) |
| Remote model over the Speech-to-Text API | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) | N/A | [`ML.TRANSCRIBE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-transcribe) | [Transcribe audio files](/bigquery/docs/transcribe) |
| Remote model over a custom model deployed to Gemini Enterprise Agent Platform | Remote model over a custom model deployed to Gemini Enterprise Agent Platform | [`CREATE MODEL`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https) | [`ML.EVALUATE`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate) | [`ML.PREDICT`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict) | [Make predictions with a custom model](/bigquery/docs/bigquery-ml-remote-model-tutorial) |

1 Some Gemini models support
[supervised tuning](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-tuned#supervised_tuning).

2 This function calls a hosted Gemini model, and
doesn't require you to create a model separately using the `CREATE MODEL`
statement.

3 You can automatically deploy an open model when you create the
BigQuery ML remote model by specifying the model's Hugging Face
or Agent Platform Model Garden ID. BigQuery
manages the Agent Platform resources of open models deployed in this
way, and lets you interact with those Agent Platform resources by
using the BigQuery ML `ALTER MODEL` and `DROP MODEL`
statements. It also lets you configure automatic undeployment of the model.
For more information, see
[Automatically deployed models](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-open#automatically_deployed_models).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
