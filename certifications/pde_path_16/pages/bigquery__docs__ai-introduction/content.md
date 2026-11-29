# Introduction to AI in BigQuery Stay organized with collections Save and categorize content based on your preferences.

Origen: https://docs.cloud.google.com/bigquery/docs/ai-introduction

- On this page
- [Choose an AI tool](#choose-feature)
- [In-console assistance and agents](#in-console-assistance)
  - [Assistive features](#assistive-features)
  - [Chat experiences](#chat-experiences)
  - [Notebook and pipeline agents](#notebook-pipeline-agents)
- [AI, search, and ML in SQL queries](#sql-ai-ml)
  - [AI functions](#ai-functions)
  - [Search and embeddings](#search)
  - [Machine learning](#machine-learning)
- [Tools for building and monitoring agents](#agent-tools)
- [Agents in your IDE or terminal](#ide-terminal-agents)
- [What's next](#whats-next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Choose an AI tool](#choose-feature)
- [In-console assistance and agents](#in-console-assistance)
  - [Assistive features](#assistive-features)
  - [Chat experiences](#chat-experiences)
  - [Notebook and pipeline agents](#notebook-pipeline-agents)
- [AI, search, and ML in SQL queries](#sql-ai-ml)
  - [AI functions](#ai-functions)
  - [Search and embeddings](#search)
  - [Machine learning](#machine-learning)
- [Tools for building and monitoring agents](#agent-tools)
- [Agents in your IDE or terminal](#ide-terminal-agents)
- [What's next](#whats-next)

# Introduction to AI in BigQuery Stay organized with collections Save and categorize content based on your preferences.

**Note:** This feature may not be available when using reservations that are created with
certain BigQuery editions. For more information about which
features are enabled in each edition, see [Introduction to
BigQuery editions](/bigquery/docs/editions-intro).

BigQuery provides AI, machine learning (ML), and agent capabilities
across several workflows:

- **In-console assistance and analysis**: write and explain code, prepare
  data, ask questions about your tables in natural language, build pipelines,
  and administer BigQuery resources in the Google Cloud console.
- **AI, search, and ML in SQL queries**: call large language models (LLMs)
  such as Gemini, perform text and vector search, and train or run
  predictive ML models directly in GoogleSQL.
- **Tools for building agents**: connect custom agents to
  BigQuery using Model Context Protocol (MCP) servers, agent
  frameworks, and skills, and stream agent interaction logs into
  BigQuery for analysis.
- **Agents in your IDE or terminal**: query data, manage pipelines, and run
  workflows from development environments such as Antigravity, VS Code, and
  command-line interfaces.

## Choose an AI tool

The following table maps common tasks to their corresponding
BigQuery feature and where you use it.

| Use case | Feature | Where to use it |
| --- | --- | --- |
| Generate, complete, or explain SQL queries | [SQL code assist](/bigquery/docs/write-sql-gemini#generate_a_sql_query) | Google Cloud console query editor |
| Ask questions about your data in natural language and get answers and charts | [Conversational analytics](/bigquery/docs/conversational-analytics) | Google Cloud console (**Agents** page) or [Conversational Analytics API](/gemini/docs/conversational-analytics-api/overview) |
| Find tables, join data, run SQL or natural language queries, and visualize results in a graphical workflow | [BigQuery data canvas](/bigquery/docs/data-canvas) | Google Cloud console |
| Generate automated questions and SQL queries from table metadata | [Data insights](/bigquery/docs/data-insights) | Google Cloud console |
| Get AI-generated recommendations to clean, transform, and enrich data | [Data preparation](/bigquery/docs/data-prep-introduction) | Google Cloud console |
| Create custom rules to translate other SQL dialects to GoogleSQL | [Interactive SQL translator](/bigquery/docs/interactive-sql-translator) | Google Cloud console |
| Analyze and troubleshoot jobs, manage reservations, trace lineage, discover resources, or optimize queries | [Gemini Cloud Assist](/bigquery/docs/use-cloud-assist) ([Preview](https://cloud.google.com/products#product-launch-stages)) | Google Cloud console toolbar chat pane |
| Generate, complete, or explain Python code | [Python code assist](/bigquery/docs/write-sql-gemini#generate_python_code) | Colab Enterprise notebooks in BigQuery |
| Automate exploratory data analysis, ML workflows, and visualizations in a notebook | [Data Science Agent](/bigquery/docs/colab-data-science-agent) | Colab Enterprise notebooks in BigQuery |
| Build, modify, and manage data pipelines using natural language prompts | [Data Engineering Agent](/bigquery/docs/data-engineering-agent-pipelines) | Google Cloud console and Dataform workspaces |
| Generate text, extract structured data, classify, score, filter, or aggregate table data with LLMs | [Generative AI functions](/bigquery/docs/generative-ai-overview) | GoogleSQL queries |
| Perform translation, document processing, audio transcription, or computer vision on table data | [Task-specific AI functions](/bigquery/docs/ai-application-overview) | GoogleSQL queries |
| Generate embeddings and run semantic or keyword search over structured, unstructured, or multimodal data | [Embeddings and vector search](/bigquery/docs/vector-search-intro) and [text search](/bigquery/docs/search) | GoogleSQL queries |
| Train, evaluate, and run predictive ML models (forecasting, anomaly detection, classification, regression, clustering) | [BigQuery ML](/bigquery/docs/bqml-introduction) | GoogleSQL queries, Google Cloud console, bq command-line tool, REST API, or notebooks |
| Connect custom AI applications or agents to BigQuery to inspect metadata, run queries, translate SQL, or manage transfers | [BigQuery MCP server](/bigquery/docs/use-bigquery-mcp), [BigQuery Migration Service MCP server](/bigquery/docs/use-bigquery-migration-mcp), [BigQuery Data Transfer Service MCP server](/bigquery/docs/use-transfer-service-mcp), [MCP Toolbox for Databases](/bigquery/docs/pre-built-tools-with-mcp-toolbox), or [Agent Development Kit (ADK)](https://google.github.io/adk-docs/integrations/bigquery/) | MCP clients and agent frameworks |
| Give agents reusable instructions and reference files for BigQuery tasks | [BigQuery agent skills](/bigquery/docs/agent-skills-overview) | Agentic clients and terminals |
| Log, monitor, and evaluate agent interactions, token usage, and latency | [BigQuery agent analytics](/bigquery/docs/bigquery-agent-analytics) | ADK, LangGraph, or BigQuery Storage Write API (gRPC) |
| Explore BigQuery resources, run queries, and build pipelines from an IDE or CLI | [Google Cloud Data Agent Kit](/data-agent-kit/overview), [MCP IDE integrations](/bigquery/docs/pre-built-tools-with-mcp-toolbox), or [Antigravity CLI](https://antigravity.google/docs/getting-started?tab=cli) | Antigravity, VS Code, Cursor, or command-line tools |

## In-console assistance and agents

When you work in the Google Cloud console or Colab Enterprise
notebooks, you can use assistive features and built-in agents to write code,
explore data, build pipelines, and manage BigQuery resources.

### Assistive features

[Gemini in
BigQuery](/bigquery/docs/gemini-overview) provides in-console
assistance for authoring queries, preparing data, and exploring tables:

- **[SQL code
  assist](/bigquery/docs/write-sql-gemini#generate_a_sql_query)**: generate,
  complete, and explain SQL queries in the query editor.
- **[Python code
  assist](/bigquery/docs/write-sql-gemini#generate_python_code)**: generate,
  complete, and explain Python code, including PySpark and
  BigQuery DataFrames, in notebooks.
- **[Data canvas](/bigquery/docs/data-canvas)**: find tables, join and query
  data using natural language, and visualize results in a directed acyclic
  graph (DAG) workspace.
- **[Data insights](/bigquery/docs/data-insights)**: generate natural language
  questions about a table and the SQL queries to answer them based on table
  metadata.
- **[Data preparation](/bigquery/docs/data-prep-introduction)**: generate
  context-aware recommendations to clean, transform, and enrich your data.
- **[Interactive SQL translator](/bigquery/docs/interactive-sql-translator)**:
  create translation rules to customize how queries from other SQL dialects
  are translated into GoogleSQL.

### Chat experiences

BigQuery offers two distinct chat experiences in the
Google Cloud console, depending on whether you want to analyze data in your
tables or manage your BigQuery environment:

- **[Conversational analytics](/bigquery/docs/conversational-analytics)**: answers
  questions about the data stored in your tables. You can chat directly with
  data sources or create configured
  [data agents](/bigquery/docs/create-data-agents) with custom metadata,
  glossary terms, instructions, and verified queries. The agent writes and
  runs SQL queries on your behalf and returns answers and visualizations.
- **[Gemini Cloud Assist](/bigquery/docs/use-cloud-assist)**
  ([Preview](https://cloud.google.com/products#product-launch-stages)): helps
  you operate and administer BigQuery. Use the chat pane in the
  Google Cloud console toolbar to discover resources, trace data lineage,
  debug failed or slow jobs, analyze slot capacity and reservations, and
  optimize or schedule queries.

### Notebook and pipeline agents

You can use the following built-in agents for data science and data engineering
workflows:

- **[Data Science Agent](/bigquery/docs/colab-data-science-agent)**: automates
  exploratory data analysis, data cleaning, ML tasks, and visualizations for
  BigQuery tables and CSV files within a
  Colab Enterprise notebook.
- **[Data Engineering
  Agent](/bigquery/docs/data-engineering-agent-pipelines)**: builds, modifies,
  and troubleshoots Dataform data pipelines to load and process
  data in BigQuery using natural language prompts.

## AI, search, and ML in SQL queries

You can run generative AI models, search unstructured and structured data, and
train predictive ML models directly in GoogleSQL.

### AI functions

BigQuery provides SQL functions that call Gemini,
partner, and open models on Gemini Enterprise Agent Platform, Cloud AI
APIs, or built-in models:

- **[General-purpose AI
  functions](/bigquery/docs/generative-ai-overview#general_purpose_ai)**: use
  these functions when you want full control over the model, prompt, output
  schema, and parameters.
- **[Managed AI
  functions](/bigquery/docs/generative-ai-overview#managed_ai_functions)**:
  use these functions for routine filtering, rating, classification, and
  aggregation tasks with a simplified syntax. BigQuery can
  choose a model for you to optimize for cost and quality.
- **[Task-specific functions](/bigquery/docs/ai-application-overview)**: call
  Cloud AI APIs from SQL for natural language processing, machine
  translation, document processing, audio transcription, and computer
  vision.

### Search and embeddings

BigQuery supports keyword and semantic search across structured,
semi-structured, and multimodal data:

- **[Text search](/bigquery/docs/search)**: use the
  [`SEARCH`
  function](/bigquery/docs/reference/standard-sql/search_functions#search) to
  perform tokenized search on unstructured text or semi-structured `JSON`
  data. You can improve search performance by creating a
  [search index](/bigquery/docs/search-index), which lets
  BigQuery optimize queries that use the `SEARCH` function, as
  well as other functions and operators.
- **[Embedding generation](/bigquery/docs/vector-search-intro)**: generate
  embeddings, which are high-dimensional numerical vectors that represent
  entities such as text or images, by using models provided by or hosted on
  Agent Platform, or by using models
  imported and run in BigQuery. You can also have
  BigQuery automatically maintain a column of embeddings by
  enabling
  [autonomous embedding generation](/bigquery/docs/autonomous-embedding-generation).
- **[Vector search](/bigquery/docs/vector-search-intro)**: find semantically
  similar items for retrieval-augmented generation (RAG) or recommendations
  using
  [`VECTOR_SEARCH`](/bigquery/docs/reference/standard-sql/search_functions#vector_search),
  [`AI.SEARCH`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-search),
  and [vector indexes](/bigquery/docs/vector-index).

### Machine learning

With BigQuery ML, you can train, evaluate, and run inference on
models for tasks such as time series forecasting, anomaly detection,
classification, regression, clustering, dimensionality reduction, and
recommendations.

You can work with BigQuery ML capabilities through the
Google Cloud console, the bq command-line tool, the REST API, or in
[Colab Enterprise notebooks](/bigquery/docs/programmatic-analysis).
Because BigQuery ML lets SQL practitioners use
existing SQL tools and skills to build and evaluate models, it democratizes ML
and speeds up model development by bringing ML to the data instead of requiring
data movement. You can use BigQuery ML to help you with the
following types of ML tasks:

- [Create and run ML models](/bigquery/docs/model-overview)
  by using GoogleSQL queries.
- [Create Colab Enterprise notebooks](/bigquery/docs/create-notebooks)
  to perform ML workflows. Notebooks
  let you use SQL and Python interchangeably, and use any AI or ML Python
  libraries for your development.
- Understand the results of your predictive ML models with
  [explainable AI](/bigquery/docs/xai-overview).
- Use the [`TimesFM`](/bigquery/docs/timesfm-model), `ARIMA_PLUS`,
  and `ARIMA_PLUS_XREG` models to
  perform [forecasting](/bigquery/docs/forecasting-overview) and
  [anomaly detection](/bigquery/docs/anomaly-detection-overview)
  on time series data.
- Use the [`TabFM` model](/bigquery/docs/tabfm-model)
  ([Preview](https://cloud.google.com/products#product-launch-stages)) to
  perform zero-shot classification and regression
  [predictions](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-predict) on tabular data.
- Generate insights about changes to key metrics in your multi-dimensional data
  with [contribution analysis](/bigquery/docs/contribution-analysis).

To learn more, see the
[Introduction to ML in BigQuery](/bigquery/docs/bqml-introduction).

## Tools for building and monitoring agents

If you're developing custom AI applications or agents that interact with
BigQuery, you can use the following tools:

- **Managed MCP servers**: connect MCP-compatible agents to managed HTTPS
  endpoints:
  - [BigQuery MCP server](/bigquery/docs/use-bigquery-mcp) to
    list resources, inspect table metadata, and run SQL queries.
  - [BigQuery Migration Service MCP
    server](/bigquery/docs/use-bigquery-migration-mcp) to translate SQL
    queries into GoogleSQL and generate DDL.
  - [BigQuery Data Transfer Service MCP
    server](/bigquery/docs/use-transfer-service-mcp) to configure and
    monitor data transfers.
- **[MCP Toolbox for
  Databases](/bigquery/docs/pre-built-tools-with-mcp-toolbox)**: run an open
  source local MCP server to connect agents to BigQuery or
  define custom tools over parameterized SQL queries.
- **[ADK
  integrations](https://google.github.io/adk-docs/integrations/bigquery/)**:
  build agents in ADK with prebuilt BigQuery
  toolsets.
- **[BigQuery agent
  skills](/bigquery/docs/agent-skills-overview)**: install reusable skill
  packages (`bigquery-basics` and `bigquery-ai-ml`) that provide agents with
  instructions and references for common BigQuery tasks.
- **[BigQuery agent
  analytics](/bigquery/docs/bigquery-agent-analytics)**: stream agent
  interaction logs—including requests, responses, tool calls, and errors—from
  ADK or LangGraph into BigQuery to analyze
  token usage, latency, and execution traces.

## Agents in your IDE or terminal

You can interact with BigQuery from your local development
environment or command line using the following tools:

- **[Data Agent Kit](/data-agent-kit/overview)**: use the IDE
  extension (for VS Code, Antigravity, and Cursor) or the coding agent plugin
  (for Antigravity CLI, Gemini CLI, Claude Code, and Codex CLI)
  to explore datasets, run queries, build pipelines, and train ML models.
- **[MCP IDE integrations](/bigquery/docs/pre-built-tools-with-mcp-toolbox)**:
  connect IDEs such as Antigravity, VS Code, Cursor, Windsurf, and Claude Code
  to BigQuery using the Antigravity MCP Store or MCP Toolbox
  for Databases.
- **[Antigravity CLI](https://antigravity.google/docs/getting-started?tab=cli)**:
  use the Antigravity CLI to run queries, manage pipelines, and interact with
  BigQuery resources.

## What's next

- For more information about assistive AI features, see
  [Gemini in BigQuery
  overview](/bigquery/docs/gemini-overview) and
  [Use Gemini Cloud Assist](/bigquery/docs/use-cloud-assist).
- For more information about conversational analytics, see
  [Conversational analytics overview](/bigquery/docs/conversational-analytics).
- For more information about generative AI functions in SQL, see
  [Generative AI overview](/bigquery/docs/generative-ai-overview).
- For more information about searching your data, see
  [Search indexed data](/bigquery/docs/search) and
  [Introduction to embeddings and vector
  search](/bigquery/docs/vector-search-intro).
- For more information about ML in BigQuery, see
  [Introduction to ML in
  BigQuery](/bigquery/docs/bqml-introduction).
- For more information about connecting agents to BigQuery, see
  [Use the BigQuery MCP
  server](/bigquery/docs/use-bigquery-mcp) and
  [Data Agent Kit overview](/data-agent-kit/overview).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-02 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-02 UTC."],[],[]]
