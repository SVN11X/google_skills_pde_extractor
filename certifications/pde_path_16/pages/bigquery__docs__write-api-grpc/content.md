# Introduction to the Storage Write API (g RPC) Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/write-api-grpc

- On this page
- [Required permissions](#required_permissions)
- [Authentication scopes](#authentication_scopes)
- [Overview of the Storage Write API (gRPC)](#overview)
  - [Default stream](#default_stream)
  - [Application-created streams](#application-created_streams)
  - [API details](#api_details)
  - [Connections](#connections)
- [Client library support](#client_library_support)
  - [Java client](#java_client)
  - [Go client](#go_client)
  - [Python client](#python_client)
  - [NodeJS client](#nodejs_client)
  - [Rust client](#rust_client)
- [Handle unavailability](#handle_unavailability)
- [Stream into partitioned tables](#stream_into_partitioned_tables)
  - [Ingestion-time partitioning](#ingestion-time_partitioning)
  - [Time-unit column partitioning](#time-unit_column_partitioning)
  - [Integer-range partitioning](#integer-range_partitioning)
- [Fluent Bit Storage Write API (gRPC) output plugin](#fluent-bit-output-plugin)
- [Apache Iceberg support](#iceberg)
- [Storage Write API (gRPC) project metrics](#metrics)
- [Use data manipulation language (DML) with recently streamed data](#use_data_manipulation_language_dml_with_recently_streamed_data)
  - [Limitations](#limitations)
- [Query streamed data with max\_staleness](#query-streamed-data-max-staleness)
- [Storage Write API (gRPC) quotas](#quotas)
  - [Calculate throughput](#calculate-throughput)
- [Storage Write API (gRPC) pricing](#pricing)
- [Example use case](#example_use_case)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Required permissions](#required_permissions)
- [Authentication scopes](#authentication_scopes)
- [Overview of the Storage Write API (gRPC)](#overview)
  - [Default stream](#default_stream)
  - [Application-created streams](#application-created_streams)
  - [API details](#api_details)
  - [Connections](#connections)
- [Client library support](#client_library_support)
  - [Java client](#java_client)
  - [Go client](#go_client)
  - [Python client](#python_client)
  - [NodeJS client](#nodejs_client)
  - [Rust client](#rust_client)
- [Handle unavailability](#handle_unavailability)
- [Stream into partitioned tables](#stream_into_partitioned_tables)
  - [Ingestion-time partitioning](#ingestion-time_partitioning)
  - [Time-unit column partitioning](#time-unit_column_partitioning)
  - [Integer-range partitioning](#integer-range_partitioning)
- [Fluent Bit Storage Write API (gRPC) output plugin](#fluent-bit-output-plugin)
- [Apache Iceberg support](#iceberg)
- [Storage Write API (gRPC) project metrics](#metrics)
- [Use data manipulation language (DML) with recently streamed data](#use_data_manipulation_language_dml_with_recently_streamed_data)
  - [Limitations](#limitations)
- [Query streamed data with max\_staleness](#query-streamed-data-max-staleness)
- [Storage Write API (gRPC) quotas](#quotas)
  - [Calculate throughput](#calculate-throughput)
- [Storage Write API (gRPC) pricing](#pricing)
- [Example use case](#example_use_case)
- [What's next](#whats_next)

# Introduction to the Storage Write API (gRPC) Stay organized with collections Save and categorize content based on your preferences.

The [BigQuery Storage Write API (gRPC)](/bigquery/docs/reference/storage/rpc) lets you
stream and batch load records into BigQuery over bidirectional gRPC
connections.

For new projects, we recommend using the Storage Write API (gRPC) instead
of the Storage Write API (REST). The Storage Write API (gRPC) has lower
ingestion pricing and more robust features, including stream-level transactions
and exactly-once delivery semantics.

## Required permissions

To use the Storage Write API (gRPC), you must have
`bigquery.tables.updateData` permissions.

The following predefined Identity and Access Management (IAM) roles include
`bigquery.tables.updateData` permissions:

- `bigquery.dataEditor`
- `bigquery.dataOwner`
- `bigquery.admin`

For more information about IAM roles and permissions in
BigQuery, see
[Predefined roles and permissions](/bigquery/docs/access-control).

## Authentication scopes

Using the Storage Write API (gRPC) requires one of the following OAuth scopes:

- `https://www.googleapis.com/auth/bigquery`
- `https://www.googleapis.com/auth/cloud-platform`
- `https://www.googleapis.com/auth/bigquery.insertdata`

For more information, see the [Authentication Overview](/docs/authentication).

## Overview of the Storage Write API (gRPC)

The core abstraction in the Storage Write API (gRPC) is a *stream*. A
stream writes data to a BigQuery table. More than one stream can
write concurrently to the same table.

### Default stream

The Storage Write API (gRPC) provides a *default stream*, designed for
streaming scenarios where you have continuously arriving data. It has the
following characteristics:

- Data written to the default stream is available immediately for query.
- The default stream supports at-least-once semantics.
- You don't need to explicitly create the default stream.

If you are migrating from the
[Storage Write API (REST)](/bigquery/docs/streaming-data-into-bigquery),
consider using the default stream. It has similar write semantics, with greater
data resiliency and fewer scaling restrictions.

API flow:

1. [`AppendRows`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.AppendRows) (loop)

For more information and example code, see
[Use the default stream for at-least-once semantics](/bigquery/docs/write-api-streaming#at-least-once).

### Application-created streams

You can explicitly create a stream if you need either of the following
behaviors:

- Exactly-once write semantics through the use of stream offsets.
- Support for additional ACID properties.

In general, application-created streams give more control over functionality at
the cost of additional complexity.

When you create a stream, you specify a *type*. The type controls when data
written to the stream becomes visible in BigQuery for reading.

#### Pending type

In *pending type*, records are buffered in a pending state until you *commit*
the stream. When you commit a stream, all of the pending data becomes
available for reading. The commit is an atomic operation. Use this type for
batch workloads, as an alternative to
[BigQuery load jobs](/bigquery/docs/batch-loading-data). For
more information, see
[Batch load data using the Storage Write API (gRPC)](/bigquery/docs/write-api-batch).

API flow:

1. [`CreateWriteStream`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.CreateWriteStream)
2. [`AppendRows`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.AppendRows) (loop)
3. [`FinalizeWriteStream`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.FinalizeWriteStream)
4. [`BatchCommitWriteStreams`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.BatchCommitWriteStreams)

#### Committed type

In *committed type*, records are available for reading immediately as you write
them to the stream. Use this type for streaming workloads that need minimal read
latency. The default stream uses an at-least-once form of the committed type.
For more information, see [Use committed type for exactly-once semantics](/bigquery/docs/write-api-streaming#exactly-once).

API flow:

1. [`CreateWriteStream`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.CreateWriteStream)
2. [`AppendRows`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.AppendRows) (loop)
3. [`FinalizeWriteStream`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.FinalizeWriteStream) (optional)

#### Buffered type

*Buffered type* is an advanced type that should generally not
be used, except with the
[Apache Beam BigQuery I/O connector](https://beam.apache.org/documentation/io/built-in/google-bigquery/).
If you have small batches that you want to guarantee appear together, use
committed type and send each batch in one request. In this type, row-level
commits are provided, and records are buffered until the rows are committed by
flushing the stream.

API flow:

1. [`CreateWriteStream`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.CreateWriteStream)
2. [`AppendRows`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.AppendRows) ⇒ [`FlushRows`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.FlushRows) (loop)
3. [`FinalizeWriteStream`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.BigQueryWrite.FinalizeWriteStream) (optional)

#### Selecting a type

Use the following flow chart to help you decide which type is best for your
workload:

### API details

Consider the following when you use the Storage Write API:

#### AppendRows

The `AppendRows` method appends one or more records to the stream. The first
call to `AppendRows` must contain a stream name along with the data schema,
specified as a [`DescriptorProto`](https://googleapis.dev/nodejs/memcache/latest/google.protobuf.DescriptorProto.html). Alternatively,
you can add a serialized arrow schema in the first call to `AppendRows` if you
are ingesting data in the Apache Arrow format. As a best practice, send a batch of
rows in each `AppendRows` call. Don't send one row at a time.

##### Proto Buffer Handling

Protocol buffers provide a language-neutral, platform-neutral, extensible
mechanism for serializing structured data in a forward-compatible and
backward-compatible way. They are advantageous in that they provide compact data
storage with fast and efficient parsing. To learn more about protocol buffers,
see [Protocol Buffer Overview](https://developers.google.com/protocol-buffers/docs/overview).

If you are going to consume the API directly with a pre-defined protocol buffer
message, the protocol buffer message cannot use a `package` specifier, and all
nested or enumeration types must be defined within the top-level root message.
References to external messages are not allowed. For an example, see
[sample\_data.proto](https://github.com/googleapis/google-cloud-python/blob/main/packages/google-cloud-bigquery-storage/samples/snippets/sample_data.proto).

The Java and Go clients support arbitrary protocol buffers, because the client
library normalizes the protocol buffer schema.

##### Apache Arrow Handling

[Apache Arrow](https://arrow.apache.org/docs/index.html) is a universal
columnar format and multi-language toolbox for data processing. Apache
Arrow provides a language-independent, column-oriented memory format for flat
and hierarchical data, organized for efficient analytic operations on modern
hardware. The Storage Write API (gRPC) supports Arrow ingestion using
serialized arrow schema and data in the
[`AppendRowsRequest` class](/python/docs/reference/bigquerystorage/latest/google.cloud.bigquery_storage_v1.types.AppendRowsRequest).
The Python, Java, and Rust client libraries include built-in support for
Apache Arrow ingestion.

#### FinalizeWriteStream

The `FinalizeWriteStream` method finalizes the stream so that no new data can be
appended to it. This method is required in
[`Pending`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.WriteStream.Type) type and optional in
[`Committed`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.WriteStream.Type) and
[`Buffered`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.WriteStream.Type) types. The default stream does not
support this method.

#### Error handling

If an error occurs, the returned `google.rpc.Status` can include a
[`StorageError`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.StorageError) in the
[error details](/apis/design/errors#error_details). Review the
[`StorageErrorCode`](/bigquery/docs/reference/storage/rpc/google.cloud.bigquery.storage.v1#google.cloud.bigquery.storage.v1.StorageError.StorageErrorCode) for find the specific error type. For
more information about the Google API error model, see
[Errors](/apis/design/errors).

**Important:** When using the gRPC API directly, if you write data to any region
except the `US` multiregion, you must include the following header in your
requests: `x-goog-request-params: write_stream=<stream_name>`, where
`<stream_name>` is the name of the write stream. You don't need to add this
header when using the client libraries.

### Connections

The Storage Write API (gRPC) is a gRPC API that uses bidirectional
connections. The `AppendRows` method creates a connection to a stream. You can
open multiple connections on the default stream. These appends are asynchronous,
which lets you send a series of writes simultaneously. Response
messages on each bidirectional connection arrive in the same order as the
requests were sent.

Application-created streams can only have a single active
connection. As a best practice,
[limit the number of active connections](/bigquery/docs/write-api-best-practices#connection_pool_management),
and use one connection for as many data writes as possible. When using the
default stream in Java, Go, or Rust, you can use
[Storage Write API (gRPC) multiplexing](/bigquery/docs/write-api-best-practices#connection_pool_management)
to write to multiple destination tables with shared connections.

Generally, a single connection supports at least 1 MBps of throughput. The upper
bound depends on several factors, such as network bandwidth, the schema of the
data, and server load. When a connection reaches the throughput limit, incoming
requests might be rejected or queued until the number of inflight requests goes
down. If you require more throughput, create more connections.

BigQuery closes the gRPC connection if the connection remains
idle for too long. If this happens, the response code is `HTTP 409`. The gRPC
connection can also be closed in the event of a server restart or for other
reasons. If a connection error occurs, create a new connection. The Java, Go,
and Rust client libraries automatically reconnect if the connection is closed.

## Client library support

Client libraries for the Storage Write API (gRPC) exist
in multiple programming languages, and expose the underlying gRPC-based API
constructs. This API leverages advanced features like bidirectional streaming,
which may necessitate additional development work to support. To that end, a
number of higher level abstractions are available for this API which simplify
those interactions and reduce developer concerns. We recommend leveraging these
other library abstractions when possible.

This section provides additional details about languages and libraries where
additional capabilities beyond the generated API has been provided to
developers.

To see code samples related to the Storage Write API (gRPC), see [All
BigQuery code samples](/bigquery/docs/samples?api=bigquerystorage).

### Java client

The Java client library provides two writer objects:

- `StreamWriter`: Accepts data in protocol buffer format.
- `JsonStreamWriter`: Accepts data in JSON format and converts it to protocol
  buffers before sending it over the wire. The `JsonStreamWriter` also supports
  automatic schema updates. If the table schema changes, the writer
  automatically reconnects with the new schema, allowing the client to send data
  using the new schema.

The programming model is similar for both writers. The main difference is how
you format the payload.

The writer object manages a Storage Write API (gRPC) connection. The writer
object automatically cleans up requests, adds the regional routing headers to
requests, and reconnects after connection errors. If you use the gRPC API
directly, you must handle these details.

You can also use the Apache Arrow ingestion format as an alternative
protocol to ingest data using the Storage Write API (gRPC). For more
information, see
[Use the Apache Arrow format to ingest data](/bigquery/docs/write-api-streaming#arrow-format).

### Go client

The Go client uses a client-server architecture to encode messages within
protocol buffer format using [proto2](https://developers.google.com/protocol-buffers/docs/reference/proto2-spec).
See the [Go documentation](https://pkg.go.dev/cloud.google.com/go/bigquery/storage/managedwriter)
for details on how to use the Go client, with example code.

### Python client

The Python client is a lower-level client that wraps the gRPC API. To use this
client, you must send the data as protocol buffers, following the API flow for
your specified type.

Avoid using [dynamic proto message generation](https://github.com/googleapis/proto-plus-python)
in Python as the performance of that library is substandard.

To learn more about using protocol buffers with Python, read the
[Protocol buffer basics in Python tutorial](https://developers.google.com/protocol-buffers/docs/pythontutorial).

You can also use the Apache Arrow ingestion format as an alternative protocol to
ingest data using the Storage Write API. For more information, see [Use the Apache Arrow format to ingest data](/bigquery/docs/write-api-streaming#arrow-format).

### NodeJS client

The NodeJS client library accepts JSON input and provides automatic reconnect
support. See the [documentation](https://www.npmjs.com/package/@google-cloud/bigquery-storage)
for details on how to use the client.

### Rust client

The Rust client library provides a `Write` client and typed writer objects for
each stream type (`DefaultWriter`, `CommittedWriter`, `PendingWriter`, and
`BufferedWriter`). The writers accept data in the Apache Arrow format and
automatically manage Storage Write API (gRPC) connections, routing headers,
retries, and reconnections after connection errors. To ingest JSON data, you
can convert JSON records into Apache Arrow record batches using the
`arrow-json` crate.

See the [Rust documentation](https://docs.rs/google-cloud-bigquery/latest/google_cloud_bigquery/client/struct.Write.html)
for details on how to use the Rust client, and see
[Use the Apache Arrow format to ingest data](/bigquery/docs/write-api-streaming#arrow-format)
for example code.

## Handle unavailability

Retrying with exponential backoff can mitigate random errors and brief periods
of service unavailability, but to avoid dropping rows during extended
unavailability requires more thought. In particular, if a client is persistently
unable to insert a row, what should it do?

The answer depends on your requirements. For example, if BigQuery
is being used for operational analytics where some missing rows are acceptable,
then the client can give up after a few retries and discard the data. If,
instead, every row is crucial to the business, such as with financial data, then
you need to have a strategy to persist the data until it can be inserted later.

One common way to deal with persistent errors is to publish the rows to a
Pub/Sub topic for later evaluation and possible insertion. Another
common method is to temporarily persist the data on the client. Both methods can
keep clients unblocked while at the same time ensuring that all rows can be
inserted once availability is restored.

## Stream into partitioned tables

The Storage Write API (gRPC) supports streaming data into
[partitioned tables](/bigquery/docs/partitioned-tables).

When the data is streamed, it is initially placed in the `__UNPARTITIONED__`
partition. After enough unpartitioned data is collected, BigQuery
repartitions the data, placing it into the appropriate partition.
However, there is no service level agreement (SLA) that defines how long it
might take for that data to move out of the `__UNPARTITIONED__` partition.

For [ingestion-time partitioned](#ingestion-time_partitioning) and
[time-unit column partitioned](#time-unit_column_partitioning) tables,
unpartitioned data can be excluded from a query by filtering out the `NULL`
values from the `__UNPARTITIONED__` partition by using one of the pseudocolumns
([`_PARTITIONTIME` or `_PARTITIONDATE`](/bigquery/docs/querying-partitioned-tables#query_an_ingestion-time_partitioned_table)
depending on your preferred data type).

### Ingestion-time partitioning

When you stream to an [ingestion-time partitioned table](/bigquery/docs/partitioned-tables#ingestion_time),
the Storage Write API (gRPC) infers the destination partition from the
current system UTC time.

If you're streaming data into a daily partitioned table, then you can override
the date inference by supplying a partition decorator as part of the request.
Include the decorator in the `tableID` parameter. For example, you can stream to
the partition corresponding to 2025-06-01 for table `table1` using the
`table1$20250601` partition decorator.

When streaming with a partition decorator, you can stream to partitions from 31
days in the past to 16 days in the future. To write to partitions for dates
outside these bounds, use a load or query job instead, as described in
[Write data to a specific partition](/bigquery/docs/load-data-partitioned-tables#write-to-partition).

Streaming using a partition decorator is only supported for daily partitioned
tables, not for hourly, monthly, or yearly partitioned tables.

### Time-unit column partitioning

When you stream to a [time-unit column partitioned table](/bigquery/docs/partitioned-tables#date_timestamp_partitioned_tables),
BigQuery automatically puts the data into the correct partition
based on the values of the table's predefined `DATE`, `DATETIME`, or `TIMESTAMP`
partitioning column. You can stream data into a time-unit column partitioned
table if the data referenced by the partitioning column is between 10 years in
the past and 1 year in the future.

### Integer-range partitioning

When you stream to an [integer-range partitioned](/bigquery/docs/partitioned-tables#integer_range)
table, BigQuery automatically puts the data into the correct
partition based on the values of the table's predefined `INTEGER` partitioning
column.

## Fluent Bit Storage Write API (gRPC) output plugin

The [Fluent Bit Storage Write API (gRPC) output plugin](https://github.com/GoogleCloudPlatform/fluentbit-bigquery-writeapi-sink/blob/main/README.md)
automates the process of ingesting JSON records into BigQuery,
eliminating the need for you to write code. With this plugin, you only need
to configure a compatible input plugin and set up a configuration file to begin
streaming data. [Fluent Bit](https://fluentbit.io/) is an open-source and
cross-platform log processor and forwarder that uses input and output plugins to
handle different types of data sources and sinks.

This plugin supports the following:

- At-least-once semantics using the default type.
- Exactly-once semantics using the committed type.
- Dynamic scaling for default streams, when backpressure is indicated.

## Apache Iceberg support

You can use the Storage Write API (gRPC) to stream data into your
Iceberg tables. For more information, see
[Apache Iceberg managed tables](/bigquery/docs/biglake-iceberg-tables-in-bigquery).

## Storage Write API (gRPC) project metrics

For metrics to monitor your data ingestion with the
Storage Write API (gRPC), use the
[`INFORMATION_SCHEMA.WRITE_API_TIMELINE` view](/bigquery/docs/information-schema-write-api)
or see
[Google Cloud metrics](/monitoring/api/metrics_gcp_a_b#gcp-bigquerystorage).

**Note:** The latency dashboard for the `AppendRows` method in the
Google Cloud console doesn't reflect bi-directional streaming request level
latency, it reflects the length of the bi-directional streaming connection.
Also, the errors dashboard for `AppendRows` reflects the bi-directional
streaming connection level error instead of the request level error. For request
level metrics, you should use
[Google Cloud metrics](/monitoring/api/metrics_gcp_a_b#gcp-bigquerystorage).

## Use data manipulation language (DML) with recently streamed data

You can use data manipulation language (DML), such as the `UPDATE`, `DELETE`, or
`MERGE` statements, to modify rows that were recently written to a BigQuery
table by the BigQuery Storage Write API (gRPC). Recent writes are those that occurred
within the last 30 minutes.

For more information about using DML to modify your streamed data, see
[Using data manipulation language](/bigquery/docs/data-manipulation-language).

### Limitations

- Support for running mutating DML statements against recently streamed data
  does not extend to data streamed using the [Storage Write API (REST)](/bigquery/docs/streaming-data-into-bigquery).
- Running mutating DML statements within a [multi-statement transaction](/bigquery/docs/transactions)
  against recently streamed data is unsupported.

## Query streamed data with `max_staleness`

By default, every time you run a query against a table with streamed data,
BigQuery returns the freshest, most up-to-date results by
including rows streamed up to the query execution time.

If your use case doesn't require real-time data freshness—for example, in
dashboards or reporting queries—you can reduce query latency and cost by
configuring data staleness. To configure data staleness, use one of the
following methods:

- **Configure staleness at the table level (CDC or materialized views)**: set the `max_staleness` option on
  your destination table to allow queries to return results based on recent data
  snapshots within the staleness interval.
  For more information, see [Change data capture `max_staleness`](/bigquery/docs/change-data-capture#query-max-staleness)
  and [Materialized views with `max_staleness`](/bigquery/docs/materialized-views-create#max_staleness).
- **Override staleness for a query or session**: set the
  [`@@max_staleness_override`](/bigquery/docs/reference/system-variables)
  system variable in your multi-statement query or session to override the
  staleness dynamically without altering table-level configurations—for
  example, `SET @@max_staleness_override = INTERVAL 10 MINUTE;`.

## Storage Write API (gRPC) quotas

For information about Storage Write API (gRPC) quotas and limits, see
[BigQuery Storage Write API (gRPC) quotas and limits](/bigquery/quotas#write-api-limits).

You can monitor your concurrent connections and throughput quota usage in the
[Google Cloud console Quotas page](https://console.cloud.google.com/iam-admin/quotas).

### Calculate throughput

Suppose your goal is to collect logs from 100 million endpoints
creating a 1,500 log record per minute. Then, you can estimate the throughput as
`100 million * 1,500 / 60 seconds = 2.5 GB per second`.
You must ensure in advance that you have adequate quota to serve this throughput.

## Storage Write API (gRPC) pricing

For pricing, see [Data ingestion pricing](https://cloud.google.com/bigquery/pricing#data_ingestion_pricing).

## Example use case

Suppose that there is a pipeline processing event data from endpoint logs.
Events are generated continuously and need to be available for querying in
BigQuery as soon as possible. As data freshness is paramount for
this use case, the
[Storage Write API (gRPC)](/bigquery/docs/write-api)
is the best choice to ingest data into BigQuery. A
[recommended architecture](/dataflow/docs/guides/templates/provided-streaming)
to keep these endpoints lean is sending events to Pub/Sub, from
where they are consumed by a streaming Dataflow pipeline which
directly streams to BigQuery.

A primary reliability concern for this architecture is how to deal with failing
to insert a record into BigQuery. If each record is important and
cannot be lost, data needs to be buffered before attempting to insert. In the
recommended architecture above, Pub/Sub can play the role of a
buffer with its message retention capabilities. The Dataflow
pipeline should be configured to retry BigQuery streaming inserts
with [truncated exponential backoff](https://en.wikipedia.org/wiki/Exponential_backoff).
After the capacity of Pub/Sub
as a buffer is exhausted, for example in the case of prolonged unavailability of
BigQuery or a network failure, data needs to be persisted on the
client and the client needs a mechanism to resume inserting persisted records
once availability is restored. For more information about how to handle this
situation, see the
[Google Pub/Sub Reliability Guide](https://medium.com/google-cloud/google-cloud-pub-sub-reliability-user-guide-part-1-publishing-12577b9069fd)
blog post.

Another failure case to handle is that of a *poison record*. A poison record is
either a record rejected by BigQuery because the record fails to
insert with a non-retryable error or a record that has not been successfully
inserted after the maximum number of retries. Both types of records should be
stored in a
"[dead letter queue](/pubsub/docs/handling-failures#dead_letter_topic)"
by the Dataflow pipeline for further investigation.

If exactly-once semantics are required, create a write stream in
[committed type](/bigquery/docs/write-api-streaming#exactly-once),
with record offsets provided by the client. This avoids duplicates, as the write
operation is only performed if the offset value matches the next append offset.
Not providing an offset means records are appended to the current end of the
stream and retrying a failed append could result in the record appearing more
than once in the stream.

If exactly-once guarantees are not required,
[writing to the default stream](/bigquery/docs/write-api#default_stream)
allows for a higher throughput and also does not count against the
[quota limit](/bigquery/docs/write-api#quotas)
on creating write streams.

[Estimate the throughput of your network](/bigquery/docs/write-api#calculate-throughput)
and ensure in advance that you have an adequate quota to serve the throughput.

If your workload is generating or processing data at a very uneven rate, then
try to smooth out any load spikes on the client and stream into
BigQuery with a constant throughput. This can simplify your
capacity planning. If that is not possible, ensure you are prepared to handle
`429` (resource exhausted) errors if and when your throughput goes over quota
during short spikes.

For a detailed example of how to use the Storage Write API (gRPC), see
[Stream data using the Storage Write API (gRPC)](/bigquery/docs/write-api-streaming).

## What's next

- [Stream data using the Storage Write API (gRPC)](/bigquery/docs/write-api-streaming)
- [Batch load data using the Storage Write API (gRPC)](/bigquery/docs/write-api-batch)
- [Supported protocol buffer and Arrow data types](/bigquery/docs/supported-data-types)
- [Storage Write API (gRPC) best practices](/bigquery/docs/write-api-best-practices)

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
