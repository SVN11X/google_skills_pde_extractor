# Introduction to BigQuery Graph Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/graph-overview

- On this page
- [Benefits of BigQuery Graph](#benefits)
- [Key capabilities](#key_capabilities)
  - [Use cases](#use_cases)
- [Tutorials](#tutorials)
- [Pricing](#pricing)
  - [Compute](#compute)
  - [Storage](#storage)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [Benefits of BigQuery Graph](#benefits)
- [Key capabilities](#key_capabilities)
  - [Use cases](#use_cases)
- [Tutorials](#tutorials)
- [Pricing](#pricing)
  - [Compute](#compute)
  - [Storage](#storage)
- [What's next](#whats_next)

# Introduction to BigQuery Graph Stay organized with collections Save and categorize content based on your preferences.

**Note:** This feature may not be available when using reservations that are created with
certain BigQuery editions. For more information about which
features are enabled in each edition, see [Introduction to
BigQuery editions](/bigquery/docs/editions-intro).

BigQuery Graph lets you use the
analytical power of BigQuery to perform graph
analysis on a large scale. When you model your data as a graph with nodes and
edges, you can use
[Graph Query Language (GQL)](/bigquery/docs/reference/standard-sql/graph-intro)
to find complex, hidden
relationships between data points that would be challenging to find using SQL.

You can create node and edge tables directly from tables or views that store
entities and relationships between entities. You don't need to modify your
existing workflows or replicate your data to use it in graph queries.

BigQuery Graph supports a graph query interface compatible with
the [ISO GQL standard](https://www.iso.org/standard/76120.html) and the
[ISO Property Graph Queries (SQL/PGQ) standard](https://www.iso.org/standard/79473.html).
This provides you with interoperability between relational and graph models by
combining well-established SQL capabilities with the expressiveness of graph
pattern matching.

## Benefits of BigQuery Graph

Graphs are a natural way to represent relationships in data. Graph databases
are used for fraud detection, recommendations, community detection,
knowledge graphs, customer profiles, data cataloging, and lineage tracking.

When your graph data is represented as tables, you must perform self joins or
recursive joins to traverse your data. Expressing graph traversal logic in SQL
leads to complex queries that are difficult to write, maintain, and debug.
BigQuery Graph lets you navigate relationships and identify
patterns in your graph data in a more intuitive way.

## Key capabilities

- **Built-in graph experience**. The ISO GQL interface offers a familiar,
  purpose-built graph experience that's based on open standards.
- **Unified relational and graph**. Full interoperability between graph
  queries and SQL breaks down data silos and lets you choose the optimal tool
  for each use case, without any operational overhead to extract, transform,
  and load (ETL).
- **Built-in search capabilities**. Rich vector and full-text search
  capabilities integrate with graph, letting you use semantic meaning and
  keywords in graph analysis.
- **Graph visualization**. Graph query results are displayed in a
  visually appealing graph format that makes data exploration, investigation,
  and explanation much easier.
- **Performance and scalability**. Graph workloads are powered by
  BigQuery's scalable, cost-effective and distributed analytics
  engine.
- **Integration with Spanner Graph**. BigQuery Graph
  and Spanner Graph share the same graph schema and query language.
  You can execute operational graph workloads in Spanner and
  run complex graph analytics in BigQuery without needing to
  remodel your data or translate your queries.
- **Query using natural language**. Ask questions about your graph using
  [conversational analytics](/bigquery/docs/conversational-analytics#graphs).
  Agents can write SQL and GQL queries and provide visualizations of your
  output. Agents can also use descriptions, synonyms, and
  [measures](/bigquery/docs/graph-measures) defined on your graph to improve
  the quality of the results. To try chatting with an agent about a graph,
  use the `Look Graph` sample agent on the BigQuery on the
  [Agents page](https://console.cloud.google.com/bigquery/agents_hub)
  to ask questions about the
  [`bigquery-public-data.thelook_ecommerce.graph`](https://console.cloud.google.com/bigquery?ws=!1m5!1m4!18m3!1sbigquery-public-data!2sthelook_ecommerce!3sgraph) graph.

### Use cases

You can use BigQuery Graph to build many types of analytic
graph workloads, including the following:

- **Financial fraud detection**. Analyze complex relationships among
  users, accounts, and transactions to identify suspicious patterns and
  anomalies, such as money laundering and irregular connections between
  entities, which can be difficult to detect using relational databases.
- **Customer profiles**. Track customer relationships, preferences, and
  purchase histories. Gain a holistic understanding of each customer to enable
  personalized recommendations, targeted marketing campaigns, and improved
  customer service experiences.
- **Social networks**. Capture user activities and interactions and use
  graph pattern matching for friend recommendations and content discovery.
- **Manufacturing and supply chain management**. Use graph patterns for
  efficient impact analysis, cost rollups, and compliance checks by modeling
  parts, suppliers, orders, availability, and defects in the graph.
- **Healthcare**. Capture patient relationships, conditions, diagnosis,
  and treatments to facilitate patient similarity analysis and treatment
  planning.
- **Transportation**. Model places, connections, distances, and costs in
  the graph, and then use graph queries to find the optimal route.

## Tutorials

The following tutorials show how to use BigQuery Graph in
different scenarios:

- [Fraud detection with BigQuery Graph](https://codelabs.developers.google.com/codelabs/fraud-bigquery-graph)
- [Build customer 360 recommendations with BigQuery Graph](https://codelabs.developers.google.com/codelabs/c360-bigquery-graph)
- [Supply chain traceability with BigQuery Graph](https://codelabs.developers.google.com/codelabs/supplychaingraph)
- [Spanner & BigQuery: Real-Time Fraud Defense Shield](https://codelabs.developers.google.com/next26/spanner-bigquery-graph)
- [Perform semantic search on a graph](/bigquery/docs/graph-search)
- [Analyze drug interactions with BigQuery Graph](https://codelabs.developers.google.com/codelabs/drug-interaction-bigquery-graph)
- [Anti-money laundering & fraud prevention with BigQuery GraphRAG](https://codelabs.developers.google.com/codelabs/graphrag-with-bigquery)
- [Customer identity resolution with BigQuery Graph](https://codelabs.developers.google.com/codelabs/identity-resolution-bigquery-graph)
- [Trace AI agent decisions with BigQuery Graph](https://codelabs.developers.google.com/bqaa-context-graph)

## Pricing

BigQuery Graph uses the BigQuery
capacity-based [pricing model](https://cloud.google.com/bigquery/pricing)
to ensure that you only pay for what you use across compute and storage.

### Compute

To run GQL queries, you must have a
[reservation](/bigquery/docs/reservations-workload-management) that uses the
[Enterprise or Enterprise Plus edition](/bigquery/docs/editions-intro).
If you use on-demand pricing,
you can call the `GRAPH_EXPAND` function to run SQL queries on your graph.
Graph queries use
[BigQuery capacity compute pricing](https://cloud.google.com/bigquery/pricing#capacity-compute-pricing)
measured in slots.

### Storage

You are charged only once for the storage of the underlying tables used to
define your graphs. Storage costs follow the standard
[BigQuery storage pricing](https://cloud.google.com/bigquery/pricing#storage-pricing)
(active or long-term storage), regardless of how many graph
models are built on top of those tables.

## What's next

- Learn how to
  [create and query a graph](/bigquery/docs/graph-create).
- Learn about [graph schemas](/bigquery/docs/graph-schema-overview).
- Learn how to [write graph queries](/bigquery/docs/graph-query-overview).
- Learn how to [visualize graphs](/bigquery/docs/graph-visualization).
- Learn about the
  [differences between BigQuery Graph and Spanner Graph](/bigquery/docs/graph-compare).
- Learn about the
  [Graph Query Language (GQL)](/bigquery/docs/reference/standard-sql/graph-intro).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
