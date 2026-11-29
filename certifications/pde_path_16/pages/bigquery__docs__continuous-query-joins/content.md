# Use stream-to-stream joins in continuous queries Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/continuous-query-joins

- On this page
- [Supported JOIN types](#supported_join_types)
- [Unsupported JOIN types](#unsupported_join_types)
- [Join data from multiple streams](#join_data_from_multiple_streams)
- [Join considerations](#join_considerations)
  - [Limitations](#limitations)
  - [Pricing considerations](#pricing_considerations)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Supported JOIN types](#supported_join_types)
- [Unsupported JOIN types](#unsupported_join_types)
- [Join data from multiple streams](#join_data_from_multiple_streams)
- [Join considerations](#join_considerations)
  - [Limitations](#limitations)
  - [Pricing considerations](#pricing_considerations)
- [What's next](#whats_next)

# Use stream-to-stream joins in continuous queries Stay organized with collections Save and categorize content based on your preferences.

**Preview**

This feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
[Service Specific
Terms](/terms/service-terms#1).
Pre-GA features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** To request support or provide feedback for this feature, send an email to
[bq-continuous-queries-feedback@google.com](mailto:bq-continuous-queries-feedback@google.com).

In BigQuery, you can use stream-to-stream joins in continuous queries
to analyze and correlate data from two or more real-time data streams.
Stream-to-stream joins are a join operation between two or more tables that
receive time-oriented data ingestion.

Common use cases for stream-to-stream joins include financial fraud detection,
building customer profiles, and optimizing supply chain management. These joins
are a key type of stateful operation. For more information about stateful
operations, see [Supported stateful
operations](/bigquery/docs/continuous-queries-introduction#supported_stateful_operations).

### Supported JOIN types

The following JOIN types are supported by continuous queries:

- Stream-to-stream JOIN-a join operation between two or more tables that
  receive time-oriented data ingestion.
- [INNER JOIN](/bigquery/docs/reference/standard-sql/query-syntax#join_types).

### Unsupported JOIN types

The following JOIN types are unsupported by continuous queries:

- Stream-to-static-table JOINs-a join where at least one joined table is a
  static table that doesn't receive time-oriented data ingestion. An example
  of a static table is a dimension table.
- Other forms of JOIN operations besides `INNER`.
- JOINs that don't have time-oriented JOIN clauses.

## Join data from multiple streams

The following query shows you how to join a taxi rides table to a taxi requests
table and identify the closest available taxi to the requester within a 5-minute
time window, and export this data into another BigQuery table:

```
INSERT INTO
 `real_time_taxi_streaming.matched_rides`
SELECT
 requests.timestamp AS request_time,
 requests.request_id,
 taxis.taxi_id,
 ST_DISTANCE(
   ST_GEOGPOINT(requests.longitude, requests.latitude),
   ST_GEOGPOINT(taxis.longitude, taxis.latitude)
   ) AS distance_in_meters,
 taxis.timestamp AS taxi_available_time
FROM
 APPENDS (TABLE `real_time_taxi_streaming.ride_requests`,
   CURRENT_TIMESTAMP() - INTERVAL 10 MINUTE) AS requests
INNER JOIN
 APPENDS (TABLE `real_time_taxi_streaming.taxirides`,
   CURRENT_TIMESTAMP() - INTERVAL 10 MINUTE) AS taxis
ON
 requests.geohash = taxis.geohash
WHERE
 taxis.ride_status = 'available'
 AND taxis._CHANGE_TIMESTAMP BETWEEN(requests._CHANGE_TIMESTAMP - INTERVAL 5 MINUTE) AND requests._CHANGE_TIMESTAMP
 AND ST_DWITHIN(
   ST_GEOGPOINT(requests.longitude, requests.latitude),
   ST_GEOGPOINT(taxis.longitude, taxis.latitude),
   2000 -- Distance in meters
   );
```

## Join considerations

The following sections describe necessary considerations when performing a
stream-to-stream join.

### Limitations

- Only `INNER JOIN` operations are supported; other forms, like `LEFT` or
  `FULL OUTER`, are not supported.
- Each side of the `INNER JOIN` operation must specify a starting time for the
  continuous query.
- In addition to a join key (for example, `table1.user_id = table2.user_id`),
  the `JOIN` clause must include a condition to restrict the
  timestamp column to a constant interval. This condition limits how long the
  system waits for a matching event to arrive in the other stream. For
  example, you can specify that an event from one stream can only be joined
  with an event from another if their timestamps are within a 5-minute
  interval. You aren't limited to symmetrical intervals. For example, you
  could use a 5-minute interval on one side of the join condition and a 1-hour
  interval on the other.
- When starting a continuous query with a stream-to-stream join, only the
  `APPENDS` function is supported. The `CHANGES` function is not supported.
- The BigQuery system time column, defined by
  `_CHANGE_TIMESTAMP`, is the only supported timestamp column for join
  operations. User-defined columns are not supported.
- When used in conjunction with windowed aggregations, you must follow all
  documented window aggregation [limitations](/bigquery/docs/window-aggregations#limitations).

### Pricing considerations

BigQuery continuous queries are billed based on the [compute
capacity (slots)](/bigquery/pricing#capacity-compute-pricing) consumed while the
job is running. This compute-based model
also applies to stateful operations like joins. Because joins require the system
to store "state" while the query is active, they consume additional slot
resources. More context or data stored within a join—for example, when you use
longer time intervals in the `JOIN` or `WHERE` clause—requires preserving more
state, which leads to higher slot utilization.

## What's next

- Learn more about [BigQuery continuous queries](/bigquery/docs/continuous-queries-introduction).
- Learn how to [use window aggregation](/bigquery/docs/window-aggregations).
- Learn how to [perform JOINs, aggregations, and windowing](/bigquery/docs/continuous-queries#join-agg-window-example).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
