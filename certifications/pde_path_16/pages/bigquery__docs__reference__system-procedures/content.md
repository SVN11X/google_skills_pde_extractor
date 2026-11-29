# System procedures reference Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/reference/system-procedures

- On this page
- [BQ.ABORT\_SESSION](#bqabort_session)
- [BQ.JOBS.CANCEL](#bqjobscancel)
- [BQ.CANCEL\_INDEX\_ALTERATION](#bqcancel_index_alteration)
- [BQ.REFRESH\_EXTERNAL\_METADATA\_CACHE](#bqrefresh_external_metadata_cache)
- [BQ.REFRESH\_MATERIALIZED\_VIEW](#bqrefresh_materialized_view)
- [BQ.SHOW\_GRAPH\_EXPAND\_SCHEMA](#bqshow_graph_expand_schema)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Reference](https://docs.cloud.google.com/bigquery/quotas)

Was this helpful?


- On this page
- [BQ.ABORT\_SESSION](#bqabort_session)
- [BQ.JOBS.CANCEL](#bqjobscancel)
- [BQ.CANCEL\_INDEX\_ALTERATION](#bqcancel_index_alteration)
- [BQ.REFRESH\_EXTERNAL\_METADATA\_CACHE](#bqrefresh_external_metadata_cache)
- [BQ.REFRESH\_MATERIALIZED\_VIEW](#bqrefresh_materialized_view)
- [BQ.SHOW\_GRAPH\_EXPAND\_SCHEMA](#bqshow_graph_expand_schema)

# System procedures reference Stay organized with collections Save and categorize content based on your preferences.

BigQuery supports the following system procedures, which can be
used similarly to user-created [stored procedures](/bigquery/docs/procedures).

## BQ.ABORT\_SESSION

**Syntax**

```
CALL BQ.ABORT_SESSION([session_id]);
```

**Description**

Terminates your current session.

You can optionally specify the [session ID](/bigquery/docs/sessions#get-id),
which lets you terminate a session if the system procedure isn't called from
that session.

For more information, see
[Terminating sessions](/bigquery/docs/sessions#terminate-session).

## BQ.JOBS.CANCEL

**Syntax**

```
CALL BQ.JOBS.CANCEL(job);
```

**Description**

Cancels a running job.

Specify the job as a string with the format `'[project_id.]job_id'`. If you run
this system procedure from a different project than the job, then you must
include the project ID. You must run the procedure in the same location as the
job.

For more information, see
[Canceling a job](/bigquery/docs/managing-jobs#cancel_jobs).

## BQ.CANCEL\_INDEX\_ALTERATION

**Preview**

This feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
[Service Specific
Terms](/terms/service-terms#1).
Pre-GA features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Syntax**

```
CALL BQ.CANCEL_INDEX_ALTERATION(table_name, index_name);
```

**Description**

Cancels a user-initiated [alteration of a search index](/bigquery/docs/reference/standard-sql/data-definition-language#alter_search_index_statement) or
[rebuild of a vector index](/bigquery/docs/reference/standard-sql/data-definition-language#alter_vector_index_rebuild_statement).

Specify the name of the table as a string with the format
`'[project_id.]dataset.table'` and the index name as a string.
If you run this system procedure from a
different project than the table, then you must include the project ID.

You must run this procedure in the same location as the indexed table. To set
the location of your query, see
[Specify locations](/bigquery/docs/locations#specify_locations).

**Example**

```
CALL BQ.CANCEL_INDEX_ALTERATION('my_project.my_dataset.indexed_table', 'my_index');
```

## BQ.REFRESH\_EXTERNAL\_METADATA\_CACHE

**Syntax**

```
CALL BQ.REFRESH_EXTERNAL_METADATA_CACHE(table_name [, [subdirectory_uri, …]]);
```

**Description**

Refreshes the metadata cache of a BigLake table or an object table.
This procedure fails if you run it against a table that has the metadata
caching mode set to `AUTOMATIC`.

To run this system procedure, you need the `bigquery.tables.update` and
`bigquery.tables.updateData` permissions.

Specify the name of the table as a string with the format
`'[project_id.]dataset.table'`. If you run this system procedure from a
different project than the table, then you must include the project ID.

For BigLake tables, you can optionally specify one or more
subdirectories of the table data directory in
Cloud Storage in the format `'gs://table_data_directory/subdirectory/.../'`.
For a selective refresh to work correctly, the Cloud Storage path
parameters must include either a specific path or a wildcard. For more
information, see [Wildcard support for Cloud Storage URIs](/bigquery/docs/external-data-cloud-storage#wildcard-support).
This lets you refresh only the table metadata from those subdirectories and
thereby avoid unnecessary metadata processing.

**Examples**

To refresh all of the metadata for a table:

```
CALL BQ.REFRESH_EXTERNAL_METADATA_CACHE('myproject.test_db.test_table')
```

To selectively refresh the metadata for a BigLake table:

```
CALL BQ.REFRESH_EXTERNAL_METADATA_CACHE('myproject.test_db.test_table', ['gs://source/uri/sub/path/d1/*', 'gs://source/uri/sub/path/d2/*'])
```

**Limitation**

- Metadata cache refresh is not supported for tables referenced by linked
  datasets over external datasets.
- Metadata cache refresh shouldn't be used in a
  [Multi-statement transaction](/bigquery/docs/transactions).

## BQ.REFRESH\_MATERIALIZED\_VIEW

**Syntax**

```
CALL BQ.REFRESH_MATERIALIZED_VIEW(view_name);
```

**Description**

Refreshes a materialized view.

Specify the name of the materialized view as a string with the format
`'[project_id.]dataset.table'`. If you run this system procedure from a
different project than the materialized view, then you must include the project
ID.

For more information, see
[Manual refresh](/bigquery/docs/materialized-views#manual_refresh).

## BQ.SHOW\_GRAPH\_EXPAND\_SCHEMA

**Syntax**

```
CALL BQ.SHOW_GRAPH_EXPAND_SCHEMA(graph_name, output_schema);
```

**Description**

Populates the `output_schema` variable that you provide with the schema of the
table returned by calling the
[`GRAPH_EXPAND` TVF](/bigquery/docs/reference/standard-sql/graph-sql-queries#graph_expand)
on `graph_name`.

Specify the name of the [graph](/bigquery/docs/graph-overview) as a string with
the format
`'[project_id.]dataset.graph'`. Each column returned by the `GRAPH_EXPAND`
TVF represents as property in the graph. The output includes the name,
type, and mode for each column. If the property
has a description or synonyms defined on it, then those appear in a
`description` field for the column. If the property defines a measure, then
the output includes `"is_measure":true` for that field.

**Examples**

```
DECLARE schema STRING;
CALL BQ.SHOW_GRAPH_EXPAND_SCHEMA('my_project.my_dataset.my_graph', schema);
SELECT schema;
```

The output looks similar to the following:

```
{
  "fields":[
    {
      "name":"Department_dept_name",
      "type":"STRING",
      "mode":"NULLABLE",
      "description":
        "{\"description\":\"The name of the academic department\",
          \"synonyms\":[\"division\"]}"
    },
    {
      "name":"Department_budget",
      "type":"FLOAT",
      "mode":"NULLABLE"
    },
    {
      "name":"Department_total_budget",
      "type":"FLOAT",
      "mode":"NULLABLE",
      "is_measure":true
    }
  ]
}
```

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
