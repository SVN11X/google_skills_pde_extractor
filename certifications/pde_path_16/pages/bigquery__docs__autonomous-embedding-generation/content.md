# Autonomous embedding generation Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/autonomous-embedding-generation

- On this page
- [Before you begin](#before_you_begin)
  - [Required roles](#required_roles)
  - [Create a connection and grant permission to a service account](#create_a_connection_and_grant_permission_to_a_service_account)
- [Create an automatically generated embedding column](#create_an_automatically_generated_embedding_column)
  - [Create a table with an automatically generated embedding column](#create)
  - [Add an automatically generated embedding column to an existing table](#add_an_automatically_generated_embedding_column_to_an_existing_table)
- [Example](#example)
  - [Generated embeddings from ObjectRef columns](#generated_embeddings_from_objectref_columns)
- [Get information about automatically generated embedding columns](#get_information_about_automatically_generated_embedding_columns)
- [Use your own reservation](#use_your_own_reservation)
- [Quotas](#quotas)
- [Troubleshooting](#troubleshooting)
- [Track costs](#track_costs)
  - [BigQuery background DML costs](#bigquery-background-dml-costs)
  - [Gemini Enterprise Agent Platform costs](#vertex-ai-costs)
- [Limitations](#limitations)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Before you begin](#before_you_begin)
  - [Required roles](#required_roles)
  - [Create a connection and grant permission to a service account](#create_a_connection_and_grant_permission_to_a_service_account)
- [Create an automatically generated embedding column](#create_an_automatically_generated_embedding_column)
  - [Create a table with an automatically generated embedding column](#create)
  - [Add an automatically generated embedding column to an existing table](#add_an_automatically_generated_embedding_column_to_an_existing_table)
- [Example](#example)
  - [Generated embeddings from ObjectRef columns](#generated_embeddings_from_objectref_columns)
- [Get information about automatically generated embedding columns](#get_information_about_automatically_generated_embedding_columns)
- [Use your own reservation](#use_your_own_reservation)
- [Quotas](#quotas)
- [Troubleshooting](#troubleshooting)
- [Track costs](#track_costs)
  - [BigQuery background DML costs](#bigquery-background-dml-costs)
  - [Gemini Enterprise Agent Platform costs](#vertex-ai-costs)
- [Limitations](#limitations)
- [What's next](#whats_next)

# Autonomous embedding generation Stay organized with collections Save and categorize content based on your preferences.

This document describes how to use autonomous embedding generation for your
data, which lets BigQuery maintain a column of embeddings on a table
based on a source column. The source column must have a `STRING` or `ObjectRef`
data type. When you add or modify data in the source column,
BigQuery automatically generates or updates the embedding
column for that data by using an Agent Platform embedding model.
This is helpful if you want to let BigQuery maintain your
embeddings when your source data is updated regularly.

Embeddings are useful for modern generative AI
applications such as Retrieval Augmented Generation (RAG), but they can be
complex to create, manage, and query. You can use
autonomous embedding generation to simplify the process of creating,
maintaining, and querying embeddings for use in similarity searches and other
generative AI applications.

For example, you can use queries similar to the following to
create a table with autonomous embedding generation
enabled, insert data, and then perform semantic search:

```
CREATE TABLE mydataset.products (
  name STRING,
  description STRING,
  description_embedding STRUCT<result ARRAY<FLOAT64>, status STRING>
    GENERATED ALWAYS AS (
      AI.EMBED(description, connection_id => 'us.example_connection',
        endpoint => 'text-embedding-005')
      # Alternatively, you can use the syntax for a built-in model.
      # AI.EMBED(description, model => 'embeddinggemma-300m')
    ) STORED OPTIONS( asynchronous = TRUE ));

# Values in the description_embedding column are automatically generated.
INSERT INTO mydataset.products (name, description) VALUES
  ('Super slingers', 'An exciting board game for the whole family'), ...;

SELECT * FROM AI.SEARCH(TABLE mydataset.products, 'description', 'A really fun toy');
```

## Before you begin

To enable autonomous embedding generation on a table, you must have the
necessary permissions and connection, and enable the [Vertex AI API](https://console.developers.google.com/apis/api/aiplatform.googleapis.com/overview)
for your project.

### Required roles

To get the permissions that
you need to enable autonomous embedding generation,
ask your administrator to grant you the
following IAM roles:

- To use a connection resource:
  [BigQuery Connections User](/iam/docs/roles-permissions/bigquery#bigquery.connectionUser)  (`roles/bigquery.connectionUser`)
  on the connection
- To create or alter a table:
  [BigQuery Data Editor](/iam/docs/roles-permissions/bigquery#bigquery.dataEditor)  (`roles/bigquery.dataEditor`)
  on the table
- Grant the connection's service account the following role so that it can access models hosted in Agent Platform endpoints:
  [Agent Platform User](/iam/docs/roles-permissions/aiplatform#aiplatform.user)  (`roles/aiplatform.user`)
  on the project that has the connection

For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

You might also be able to get
the required permissions through [custom
roles](/iam/docs/creating-custom-roles) or other [predefined
roles](/iam/docs/roles-overview#predefined).

### Create a connection and grant permission to a service account

To enable autonomous embedding generation on a table, you must
[create a Cloud resource connection](/bigquery/docs/permissions-for-ai-functions#create_a_connection).
Then, [grant](/bigquery/docs/permissions-for-ai-functions#grant_access_to_the_service_account)
the [Agent Platform User role](/iam/docs/roles-permissions/aiplatform#aiplatform.user)
(`roles/aiplatform.user`) to the service account that was created when you
created the connection.

## Create an automatically generated embedding column

You can either create an automatically generated embedding column within a new table or add one to an existing table.

When you define the
[`AI.EMBED` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-embed)
for an automatically generated embedding column, if you don't specify the
`task_type` argument and your model supports `task_type`, then
BigQuery sets `task_type` to `RETRIEVAL_DOCUMENT` by default.
When you query the table by using the
[`AI.SEARCH` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-search)
or the
[`VECTOR_SEARCH` function](/bigquery/docs/reference/standard-sql/search_functions#vector_search),
BigQuery generates the query embedding on the fly using the
following `task_type` behavior:

- If the table's embedding column uses `RETRIEVAL_DOCUMENT`, whether by
  default or explicitly specified, then BigQuery uses
  `RETRIEVAL_QUERY` to embed the search query.
- Otherwise, BigQuery uses the same `task_type` configured for
  the table's embedding column.

### Create a table with an automatically generated embedding column

You can use autonomous embedding generation to generate embeddings by using
the [`AI.EMBED` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-embed)
in a
[`CREATE TABLE` statement](/bigquery/docs/reference/standard-sql/data-definition-language#create_table_statement).

[SQL](#sql)  [bq](#bq)

Use a `CREATE TABLE` statement to create a table with an
automatically generated embedding column. To create the table, follow these steps:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, enter the following statement:

   ```
   CREATE TABLE DATASET_ID.TABLE (
     [COLUMN, ...]
     SOURCE_COL { STRING | ObjectRef },
     EMBEDDING_COL_NAME STRUCT<result ARRAY<FLOAT64>, status STRING>
       GENERATED ALWAYS AS (
         AI.EMBED(
           SOURCE_COL,
           {
             connection_id => CONNECTION_ID,
             endpoint => ENDPOINT |
             model => MODEL
           })
       )
       STORED OPTIONS (asynchronous = TRUE)
   );
   ```

   Replace the following:

   - `DATASET_ID`: the name of the dataset in which you want to create the table.
   - `TABLE`: the name of the table on which to create autonomous embedding generation.
   - `COLUMN, ...`: any columns that your table should contain besides the column that you want to automatically embed.
   - `SOURCE_COL`: the name of the `STRING` or `ObjectRef` column that you want to automatically embed.
   - `EMBEDDING_COL_NAME`: the name of the automatically generated embedding column.
   - `CONNECTION_ID`: a `STRING` value that contains the name of a connection to use, such as `my_project.us.example_connection`. You must grant the [Agent Platform User](/vertex-ai/docs/general/access-control#aiplatform.user) role to the connection's service account in the project in which you create the table.
   - `ENDPOINT`: a `STRING` value that specifies a supported Agent Platform [text embedding model](/vertex-ai/generative-ai/docs/model-reference/text-embeddings-api) endpoint to use for the text embedding model. The endpoint value that you specify must include the model version, for example, `text-embedding-005`. If you specify the model name rather than a URL, BigQuery ML automatically identifies the model and uses the model's full endpoint.
   - `MODEL` ([Preview](https://cloud.google.com/products#product-launch-stages)): a `STRING` value that specifies a built-in text embedding model. The only supported value is the [`embeddinggemma-300m` model](https://ai.google.dev/gemma/docs/embeddinggemma/model_card). If you specify this parameter, you can't specify the `endpoint` or `connection_id` parameters. When you specify the `MODEL` parameter, your data stays in BigQuery and your slots are used to create the embeddings; no data is sent to Agent Platform and no charges are incurred in Agent Platform.
3. Click play\_circle **Run**.

For more information about how to run queries, see [Run an interactive query](/bigquery/docs/running-queries#queries).

To create a table with an automatically generated embedding column using
the bq command-line tool, use the `bq mk` command with a JSON schema file that
defines the table schema:

1. Create a JSON schema file. The following example shows a schema that
   creates an embedding column based on a source column. This example
   uses a Agent Platform endpoint for embedding generation.

   ```
   [
     {
       "name": "SOURCE_COL",
       "type": "STRING"
     },
     {
       "fields": [
         {
           "mode": "REPEATED",
           "name": "result",
           "type": "FLOAT"
         },
         {
           "name": "status",
           "type": "STRING"
         }
       ],
       "generatedColumn": {
         "generationExpressionInfo": {
           "asynchronous": true,
           "generationExpression": "AI.EMBED(SOURCE_COL, connection_id => 'CONNECTION_ID', endpoint => 'ENDPOINT')",
           "stored": true
         },
         "generatedMode": "GENERATED_ALWAYS"
       },
       "name": "EMBEDDING_COL_NAME",
       "type": "RECORD"
     }
   ]
   ```

   If you are using a built-in model instead of a Agent Platform
   endpoint, use syntax similar to the following for
   `generationExpression`:
   `"AI.EMBED(SOURCE_COL, model => 'MODEL')"`

   For information about the values to use, see the descriptions for
   `SOURCE_COL`,
   `EMBEDDING_COL_NAME`,
   `CONNECTION_ID`, `ENDPOINT`,
   and `MODEL` in the **SQL** tab.
2. Save the schema to a file such as `schema.json`.
3. Create the table by using the `bq mk --table` command:

   ```
   bq mk --table DATASET_ID.TABLE schema.json
   ```

Replace the following:

- `DATASET_ID`: The name of the dataset in which you want to create the table.
- `TABLE`: The name of the table on which to create autonomous embedding
  generation.
- `COLUMN, ...`: Any columns that your table should contain besides the column
  that you want to automatically embed.
- `STRING_COL`: The name of the `STRING` column that you want to automatically
  embed.
- `EMBEDDING_COL_NAME`: The name of the automatically generated embedding
  column.
- `CONNECTION_ID`: A `STRING` value that contains the name of a connection
  to use, such as `my_project.us.example_connection`. You must grant the
  [Agent Platform User](/vertex-ai/docs/general/access-control#aiplatform.user)
  role to the connection's service account in the project in which you
  create the table.
- `ENDPOINT`: a `STRING` value that specifies a
  supported Agent Platform
  [text embedding model](/gemini-enterprise-agent-platform/reference/models/text-embeddings-api)
  endpoint to use for the text embedding model. The endpoint
  value that you specify must include the model version, for example
  `text-embedding-005`. If you specify the model name rather than a
  URL, BigQuery ML automatically identifies the model and uses
  the model's full endpoint.
- `MODEL` ([Preview](https://cloud.google.com/products#product-launch-stages)):
  a `STRING` value that specifies a built-in text embedding model.
  The only supported value is the
  [`embeddinggemma-300m` model](https://ai.google.dev/gemma/docs/embeddinggemma/model_card).
  If you specify this parameter, you can't specify the `endpoint`
  or `connection_id` parameters.

  When you specify the `MODEL` parameter,
  your data stays in BigQuery and your slots are used to create
  the embeddings; no data is sent to Agent Platform and no charges
  are incurred in Agent Platform.

### Add an automatically generated embedding column to an existing table

You can also add an automatically generated embedding column to an existing table by
using an [`ALTER TABLE ADD COLUMN` statement](/bigquery/docs/reference/standard-sql/data-definition-language#alter_table_add_column_statement).

[SQL](#sql)  [bq](#bq)

Use an `ALTER TABLE ADD COLUMN` statement to add an
automatically generated embedding column to an existing table. To add the
column, follow these steps:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, enter the following statement:

   ```
   ALTER TABLE DATASET_ID.TABLE
     ADD COLUMN EMBEDDING_COL_NAME
       STRUCT<result ARRAY<FLOAT64>, status STRING>
       GENERATED ALWAYS AS (
         AI.EMBED(
           SOURCE_COL,
           {
             connection_id => CONNECTION_ID,
             endpoint => ENDPOINT |
             model => MODEL
           })
       )
       STORED OPTIONS (asynchronous = TRUE)
   ;
   ```

   Replace the following:

   - `DATASET_ID`: the name of the dataset containing the table.
   - `TABLE`: the name of the table to which you want to add the automatically generated embedding column.
   - `EMBEDDING_COL_NAME`: the name of the automatically generated embedding column.
   - `SOURCE_COL`: the name of the `STRING` or `ObjectRef` column that you want to automatically embed.
   - `CONNECTION_ID`: a `STRING` value that contains the name of a connection to use, such as `my_project.us.example_connection`.
   - `ENDPOINT`: a `STRING` value that specifies a supported Agent Platform [text embedding model](/vertex-ai/generative-ai/docs/model-reference/text-embeddings-api) endpoint to use for the text embedding model.
   - `MODEL` ([Preview](https://cloud.google.com/products#product-launch-stages)): a `STRING` value that specifies a built-in text embedding model. The only supported value is the [`embeddinggemma-300m` model](https://ai.google.dev/gemma/docs/embeddinggemma/model_card). If you specify this parameter, you can't specify the `endpoint` or `connection_id` parameters. When you specify the `MODEL` parameter, your data stays in BigQuery and your slots are used to create the embeddings; no data is sent to Agent Platform and no charges are incurred in Agent Platform.
3. Click play\_circle **Run**.

For more information about how to run queries, see [Run an interactive query](/bigquery/docs/running-queries#queries).

To add an automatically generated embedding column to an existing table using
the bq command-line tool, use the `bq update` command with a JSON schema file that
defines the updated table schema:

1. Get the table's current schema and save it to a file such as `schema.json`:

   ```
   bq show --schema --format=prettyjson DATASET_ID.TABLE > schema.json
   ```
2. Edit `schema.json` to add the definition for the new automatically
   generated embedding column. The following example shows the definition
   for an embedding column based on a source column. This example
   uses a Agent Platform endpoint for embedding generation.

   ```
   [
     {
       "name": "SOURCE_COL",
       "type": "STRING"
     },
     {
       "fields": [
         {
           "mode": "REPEATED",
           "name": "result",
           "type": "FLOAT"
         },
         {
           "name": "status",
           "type": "STRING"
         }
       ],
       "generatedColumn": {
         "generationExpressionInfo": {
           "asynchronous": true,
           "generationExpression": "AI.EMBED(SOURCE_COL, connection_id => 'CONNECTION_ID', endpoint => 'ENDPOINT')",
           "stored": true
         },
         "generatedMode": "GENERATED_ALWAYS"
       },
       "name": "EMBEDDING_COL_NAME",
       "type": "RECORD"
     }
   ]
   ```

   If you are using a built-in model instead of a Agent Platform
   endpoint, use syntax similar to the following for
   `generationExpression`:
   `"AI.EMBED(SOURCE_COL, model => 'MODEL')"`

   For information about the values to use, see the descriptions for
   `SOURCE_COL`,
   `EMBEDDING_COL_NAME`,
   `CONNECTION_ID`, `ENDPOINT`,
   and `MODEL` in the **SQL** tab.
3. Update the table by using the `bq update --table` command:

   ```
   bq update --table DATASET_ID.TABLE schema.json
   ```

   Replace the following:

   - `DATASET_ID`: the name of the dataset containing the table.
   - `TABLE`: the name of the table to which you want to add the automatically generated embedding column.

The background embedding generation job starts shortly after your table is
created or altered, or after you update data in the source column.

To track the progress of the embedding generation, you can use a query
similar to the following:

```
SELECT
  COUNT(*) AS total_num_rows,
  COUNTIF(description_embedding IS NOT NULL
          AND description_embedding.status = '') AS total_num_generated_embeddings
FROM
  PROJECT_ID.DATASET_ID.TABLE;
```

After you have the table with embeddings, you can
[create a vector index](/bigquery/docs/vector-index#choose-vector-index-type)
on the `STRUCT` column that contains the automatically generated embedding.

## Example

Suppose you are a large retailer that sells many different products. You have a
table of product names and descriptions and you want to help your customers
find the products they're looking for. The following queries show you how to
set up autonomous embedding generation to assist with semantic search of your
product descriptions.

First, create a dataset:

```
CREATE SCHEMA mydataset;
```

Next, create a table with autonomous embedding generation enabled to hold your
product information. The automatically generated column is called
`description_embedding` and it's based on the `description` column.

```
# Create a table of products and descriptions with a generated embedding column.
CREATE TABLE mydataset.products (
  name STRING,
  description STRING,
  description_embedding STRUCT<result ARRAY<FLOAT64>, status STRING>
    GENERATED ALWAYS AS (
      AI.EMBED(description, connection_id => 'us.example_connection',
        endpoint => 'text-embedding-005')
      # Alternatively, you can use the syntax for a built-in model.
      # AI.EMBED(description, model => 'embeddinggemma-300m')
    ) STORED OPTIONS( asynchronous = TRUE )
);
```

The following query inserts some product names and descriptions into the table.
You don't specify a value for `description_embedding` because it's generated
automatically.

```
# Insert product descriptions into the table.
# The description_embedding column is automatically updated.
INSERT INTO mydataset.products (name, description) VALUES
  ("Lounger chair", "A comfortable chair for relaxing in."),
  ("Super slingers", "An exciting board game for the whole family."),
  ("Encyclopedia set", "A collection of informational books.");
```

You can optionally create a vector index on the table to speed up searching.
A vector index requires more than three rows, so the following query assumes
that you have inserted additional data. Every time you insert data, the
`description_embedding` column is automatically updated.

```
CREATE VECTOR INDEX my_index
ON mydataset.products(description_embedding)
OPTIONS(index_type = 'IVF');
```

Finally, you can use the
[`AI.SEARCH` function](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-search)
to perform semantic search on your products for a fun toy:

```
# Search for products that are fun to play with.
SELECT base.name, base.description, distance
FROM AI.SEARCH(TABLE mydataset.products, 'description', "A really fun toy");

/*------------------+----------------------------------------------+----------------------+
 | name             | description                                  | distance             |
 +------------------+----------------------------------------------+----------------------+
 | Super slingers   | An exciting board game for the whole family. | 0.80954913893618929  |
 | Lounger chair    | A comfortable chair for relaxing in.         | 0.938933930620146    |
 | Encyclopedia set | A collection of informational books.         | 1.1119297739353384   |
 +------------------+----------------------------------------------+----------------------*/
```

### Generated embeddings from `ObjectRef` columns

You can add generated embedding columns for an `ObjectRef` column in a table.

The following example shows how to create a table with an `ObjectRef` column
and then add a generated embedding column for that column:

```
# Create a table with ObjectRef columns.
CREATE TABLE mydataset.images AS
SELECT
  REGEXP_EXTRACT(ref.uri, r'.*/(.*).jpg$') AS name,
  ref
FROM mydataset.object_table;

# Add a generated embedding column for the ObjectRef column.
ALTER TABLE mydataset.images
ADD COLUMN image_embedding STRUCT<result ARRAY<FLOAT64>, status STRING>
GENERATED ALWAYS AS (
  AI.EMBED(
    ref,
    connection_id => "us.my_connection",
    endpoint => "multimodalembedding@001")
)
STORED OPTIONS (asynchronous = true);
```

## Get information about automatically generated embedding columns

To verify that a column is an automatically generated embedding column, query
the
[`INFORMATION_SCHEMA.COLUMNS` view](/bigquery/docs/information-schema-columns).

The following query shows you information about all of your automatically
generated embedding columns:

```
SELECT *
FROM PROJECT_ID.DATASET_ID.INFORMATION_SCHEMA.COLUMNS
WHERE is_generated = 'ALWAYS';
```

The `generation_expression` field shows you the call to the `AI.EMBED` function
that is used to generate the embeddings on the column, including the default
`task_type => 'RETRIEVAL_DOCUMENT'` argument if you didn't specify a
`task_type` for a model that supports it.

## Use your own reservation

By default, BigQuery uses on-demand slots to handle the
processing required to maintain the generated embedding column. To ensure
predictable and consistent performance, you can
optionally
[create a reservation](/bigquery/docs/reservations-tasks)
and set the `job_type` to `BACKGROUND`. When a background reservation is
present, BigQuery uses it to maintain the generated embedding
column instead.

## Quotas

When you use a Agent Platform endpoint for embedding generation by
specifying the `endpoint` parameter in the `AI.EMBED` function,
BigQuery sends requests to Agent Platform to generate
embeddings. These requests are subject to the [quotas for
Agent Platform](/vertex-ai/generative-ai/docs/quotas). The quota for
requests per minute for your embedding model directly affects the throughput of
background embedding generation jobs. If embedding generation is slow, request a
higher quota limit for Agent Platform by following the instructions in
[Requesting a higher quota](/docs/quota/view-manage#request_higher_quota). If
you specify the `model` parameter in the `AI.EMBED` function, embeddings are
generated within BigQuery and no requests are sent to
Agent Platform, so Agent Platform quotas don't apply.

## Troubleshooting

The generated embedding column contains two fields: `result` and `status`.
If an error occurs when BigQuery tries to generate an embedding
for a particular row in your table, then the `result` field is `NULL` and the
`status` field describes the error. For example, if the source column is `NULL`
then the `result` embedding is also `NULL` and the status is
`NULL value is not supported for embedding generation`.

A more severe error can stall embedding generation. In this case, you can
query the `async_generation_status` column in the
[`INFORMATION_SCHEMA.COLUMNS` view](/bigquery/docs/information-schema-columns)
to identify the blocking error.

Blocking errors can include the following:

- Permission denied errors
- Not found errors
- Unsupported embedding model endpoint errors
- Vertex AI API not enabled errors

Once the next embedding generation job succeeds, the `async_generation_status`
column is cleared.

The following query shows you how to check for blocking errors:

```
SELECT
  column_name,
  async_generation_status
FROM
  mydataset.INFORMATION_SCHEMA.COLUMNS
WHERE
  table_name = 'images';
```

If the `image_embedding` column has a blocking error, the result is similar to
the following:

```
[
  {
    "column_name": "image_embedding",
    "async_generation_status": {
      "blocking_error": {
        "message": "<service_account> does not have the permission to access resources used by AI.EMBED. Please follow https://docs.cloud.google.com/bigquery/docs/permissions-for-ai-functions to set up permissions.",
        ...
      }
    }
  }
]
```

You can also query the
[`INFORMATION_SCHEMA.JOBS` view](/bigquery/docs/information-schema-jobs)
for the background job and look at the information in the `error_result` field.
The job ID of a background embedding job is prefixed with `gc_`. For example,
the following query extracts all background jobs whose error result isn't
`NULL`:

```
SELECT * FROM `region-REGION.INFORMATION_SCHEMA.JOBS` j
WHERE EXISTS (
  SELECT 1
  FROM unnest(j.referenced_tables) t
  WHERE
    j.project_id = 'PROJECT_ID'
    AND t.dataset_id = 'DATASET_ID'
    AND t.table_id = 'TABLE'
)
AND starts_with(job_id, 'gc')
AND error_result IS NOT NULL
ORDER BY j.creation_time DESC;
```

## Track costs

Autonomous embedding generation costs fall into the following categories.

### BigQuery background DML costs

Generated embeddings are written to your table using background DML jobs.
By default, BigQuery uses on-demand slots to handle these jobs.
The table's project is billed following the
[DML on-demand billing model](/bigquery/docs/reference/standard-sql/dml-syntax).

Alternatively, to ensure predictable and consistent performance, you can
[create a reservation](/bigquery/docs/reservations-tasks)
and set the `job_type` to `BACKGROUND`. When a background reservation is
present, BigQuery uses it to run the background DML jobs. And
the background reservation will be billed for slot time usage from the
background DML jobs.

To track the `total_slot_ms` and `total_bytes_billed` values for background DML
jobs on a table, query the
[`INFORMATION_SCHEMA.JOBS` view](/bigquery/docs/information-schema-jobs) for
jobs with a `job_id` prefix of `gc_`:

```
SELECT
  job_id,
  creation_time,
  reservation_id,
  total_slot_ms,
  total_bytes_processed,
  total_bytes_billed
FROM
  `region-REGION.INFORMATION_SCHEMA.JOBS` j
WHERE
  EXISTS (
    SELECT 1
    FROM UNNEST(j.referenced_tables) t
    WHERE
      j.project_id = 'PROJECT_ID'
      AND t.dataset_id = 'DATASET_ID'
      AND t.table_id = 'TABLE'
  )
  AND STARTS_WITH(job_id, 'gc_')
ORDER BY
  j.creation_time DESC;
```

Replace the following:

- `REGION`: the [dataset region](/bigquery/docs/locations) that contains your
  table, for example, `us`.
- `PROJECT_ID`: the ID of the project that contains your table.
- `DATASET_ID`: the name of the dataset that contains your table.
- `TABLE`: the name of the table with autonomous embedding generation enabled.

If you specify the built-in `embeddinggemma-300m` model using the `model`
parameter in the `AI.EMBED` function, BigQuery also generates the
embeddings directly within these background DML jobs using
BigQuery slots. No requests are sent to
Agent Platform and no
Agent Platform charges are incurred. For more
information, see
[Choose a model](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-embed#choose_a_model).

### Gemini Enterprise Agent Platform costs

When you specify a Gemini Enterprise Agent Platform model using the
`endpoint` parameter in the `AI.EMBED` function, autonomous embedding generation
sends requests to Gemini Enterprise Agent Platform, which can incur
costs. To track the Agent Platform costs
incurred by background embedding jobs, follow these steps:

1. [View your billing reports](/billing/docs/how-to/reports) in
   Cloud Billing.
2. [Use filters](/billing/docs/how-to/reports#filters) to refine your results.

   For services, select **Vertex AI**.
3. To see the charges for a specific job,
   [filter by label](/billing/docs/how-to/reports#filter-by-labels).

   Set the key to `bigquery_ml_job` and the value to the
   [job ID](/bigquery/docs/managing-jobs#view-job) of the embedding job.
   Background embedding jobs all have a prefix of `gc_`.

It can take up to 24 hours for some charges to appear in Cloud Billing.

## Limitations

- Each table supports at most one automatically generated embedding column.
- Concurrent DML operations can cause delays and temporary failures in
  embedding generation. For better performance and to reduce costs, we
  recommend injecting data in batches and avoiding frequent DML updates.
- If you are using the [legacy streaming API](/bigquery/docs/write-api-rest)
  to ingest data, then there might be some delays before the embedding
  generation starts.
- When using the [BigQuery Storage Write API (gRPC)](/bigquery/docs/write-api-grpc),
  background embedding generation jobs may fail if a streaming write job is
  running concurrently. When this occurs, the
  Agent Platform quota and background DML
  costs are wasted. Using the Storage Write API (gRPC) also causes
  concurrent embedding generation jobs on the table, but this is handled by
  BigQuery and no
  Agent Platform quota or background DML
  costs are wasted.
- For higher throughput on Agent Platform remote endpoints, we recommend
  using text embedding models over Gemini models. For more
  information, see [Quotas](#quotas).
- There is no indication that a column is automatically generated when you
  view a table's schema using the Google Cloud console
  or the `ddl` field of the `INFORMATION_SCHEMA.TABLES` view.
- If you create a copy, clone, or snapshot of a table that has a generated
  embedding column, only the data is copied. The generation configuration
  doesn't apply to the new table, and updates to the source column of the
  new table won't result in new embeddings.
- If you restore a table that had autonomous embedding generation enabled
  from a snapshot, the embedding generation configuration isn't restored.
- When using the BigQuery API, you can only specify the
  `generatedColumn` property when creating a new column. You cannot add,
  update, or remove the `generatedColumn` property on an existing column.
- After you create the generated embedding column, the following
  limitations apply:

  - You can't drop or rename the source column, but you can still
    drop or rename the generated embedding column. If you drop the
    embedding column, then you can drop or rename the source column.
  - You can't change the data type of the source column or generated
    embedding column.
- You can't specify default values for automatically
  generated embedding columns.
- You can't directly write to generated embedding columns by using these
  methods:

  - DML
  - Streaming writes
  - `bq insert`
  - `bq load`
  - `bq copy -a`
- Tables with generated embedding columns don't support any
  column-level security policies, such as policy tags.
- When you call a search function, such as
  [`VECTOR_SEARCH`](/bigquery/docs/reference/standard-sql/search_functions#vector_search)
  or
  [`AI.SEARCH`](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-search),
  rows with missing embeddings in the base table are skipped during the
  search.
- You can't create a partitioned vector index on a table that has autonomous
  embedding generation enabled.
- If you create a vector index on the automatically generated embedding
  column, then index training starts after at least 80% of the rows
  have generated embeddings. You can check the progress of the embedding
  generation by following these steps:

  Query the percentage of embeddings on your table that have been generated:

  ```
  SELECT
    COUNTIF(description_embedding IS NOT NULL
    AND description_embedding.status = '') * 100.0 / COUNT(*) AS percent
  FROM PROJECT_ID.DATASET_ID.TABLE;
  ```

## What's next

- Learn more about [creating and managing vector indexes](/bigquery/docs/vector-index).
- See the [Introduction to vector search](/bigquery/docs/vector-search-intro).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
