# Understand
BigQuery editions Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/editions-intro

- On this page
- [BigQuery editions features](#editions_features)
  - [Administration features](#administration_features)
  - [Analysis features](#analysis_features)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [BigQuery editions features](#editions_features)
  - [Administration features](#administration_features)
  - [Analysis features](#analysis_features)
- [What's next](#whats_next)

# Understand BigQuery editions Stay organized with collections Save and categorize content based on your preferences.

BigQuery provides three editions which support different types of
workloads and the features associated with them. You can enable editions when
you [reserve BigQuery
capacity](/bigquery/docs/reservations-intro#reservations).
BigQuery also provides an [on-demand (per TiB processed)
model](https://cloud.google.com/bigquery/pricing#on_demand_pricing). You can choose to use editions and
the on-demand model at the same time on a per-project basis. For more information about BigQuery editions pricing, see [BigQuery pricing](https://cloud.google.com/bigquery/pricing).

Each edition provides a set of capabilities at a different price point to meet
the requirements of different types of organizations. You can create a
[reservation](/bigquery/docs/reservations-intro) or a [capacity
commitment](/bigquery/docs/reservations-details#commitments) associated with an
edition. To change the edition associated with a reservation, you must delete
and recreate the reservation with the new edition type. For more information,
see [Update a
reservation](/bigquery/docs/reservations-tasks#update_reservations).
Reservations configured to use [slots
autoscaling](/bigquery/docs/slots-autoscaling-intro) automatically scale to
accommodate the demands of their workloads. Capacity commitments are not
required to purchase slots, but can reduce costs. Because BigQuery editions are a
property of compute power, not storage, you can query datasets regardless of how
they are stored provided your edition supports the capabilities that you want to
use. Slots from all editions are subject to the same quota. Your quota is not
fulfilled on a per-edition basis. For more information about quotas, see [Quotas
and limits](/bigquery/quotas#reservations).

## BigQuery editions features

The following tables lists the features available in each edition. Features
outside of your edition are blocked or lack capabilities.

Don't use edition tiers to restrict access to specific features, because the
features assigned to each edition can change over time. For example, don't
assign projects to Standard edition reservations as a way of disallowing
access to BigQuery ML.

### Administration features

|  | **Standard** | **Enterprise** | **Enterprise Plus** | **On-demand pricing** |
| --- | --- | --- | --- | --- |
| **[Pricing model](https://cloud.google.com/bigquery/pricing#analysis_pricing_models)** | Slot-hours (1 minute minimum by default; opt in to [BigQuery fluid scaling](/bigquery/docs/reference/standard-sql/data-definition-language#reservation_option_list) for no minimum duration) | Slot-hours (1 minute minimum by default; opt in to [BigQuery fluid scaling](/bigquery/docs/reference/standard-sql/data-definition-language#reservation_option_list) for no minimum duration) | Slot-hours (1 minute minimum by default; opt in to [BigQuery fluid scaling](/bigquery/docs/reference/standard-sql/data-definition-language#reservation_option_list) for no minimum duration) | Pay per query with free tier |
| **[Monthly Service Level Objective (SLO)](https://cloud.google.com/bigquery/sla)** | >=99.9% | >=99.99% | >=99.99% | >=99.99% |
| **[Compliance controls](/assured-workloads/docs/supported-products)** | No access to compliance controls through Assured Workloads | No access to compliance controls through Assured Workloads | [Compliance controls through Assured Workloads](/assured-workloads/docs/supported-products) | [Compliance controls through Assured Workloads](/assured-workloads/docs/supported-products) |
| **[Business Intelligence acceleration](/bigquery/docs/bi-engine-intro)** | No access to [query acceleration through BI Engine](/bigquery/docs/bi-engine-reserve-capacity) | [Query acceleration through BI Engine](/bigquery/docs/bi-engine-reserve-capacity) | [Query acceleration through BI Engine](/bigquery/docs/bi-engine-reserve-capacity) | [Query acceleration through BI Engine](/bigquery/docs/bi-engine-reserve-capacity) |
| **[Workload management](/bigquery/docs/reservations-intro)** | Users cannot set the [maximum concurrency target](/bigquery/docs/query-queues#set_the_maximum_concurrency_target) | Advanced workload management ([idle capacity sharing](/bigquery/docs/slots#idle_slots), [target concurrency](/bigquery/docs/query-queues)) | Advanced workload management ([idle capacity sharing](/bigquery/docs/slots#idle_slots), [target concurrency](/bigquery/docs/query-queues)) | On-demand users don't have access to Advanced workload management |
| **[Compute model](/bigquery/docs/reservations-intro)** | [Autoscaling](/bigquery/docs/slots-autoscaling-intro) | [Autoscaling + Baseline](/bigquery/docs/slots-autoscaling-intro) | [Autoscaling + Baseline](/bigquery/docs/slots-autoscaling-intro) | On-demand |
| **[Maximum reservation size](/bigquery/docs/reservations-workload-management)** | 1,600 slots | [Quota](/bigquery/quotas#reservations) | [Quota](/bigquery/quotas#reservations) | [Quota](/bigquery/quotas#reservations) |
| **[Maximum reservations per administration project](/bigquery/docs/reservations-workload-management#admin-project)** | 10 reservations per administration project, up to 16,000 slots per organization | 200 | 200 | No access to reservations |
| **[Commitment plans](/bigquery/docs/reservations-details)** | No access to capacity commitments | [1-year commitment at 20% discount or 3-year commitment at 40% discount](/bigquery/docs/reservations-details#annual_commitments) | [1-year commitment at 20% discount or 3-year commitment at 40% discount](/bigquery/docs/reservations-details#annual_commitments) | No access to capacity commitments |
| **[Assignments](/bigquery/docs/reservations-assignments)** | [Project assignments](/bigquery/docs/reservations-assignments) | [Project, folder, or organization assignments](/bigquery/docs/reservations-assignments) | [Project, folder, or organization assignments](/bigquery/docs/reservations-assignments) | No assignments |
| **[Supported assignment types](/bigquery/docs/reservations-assignments)** | `QUERY`,  `PIPELINE` | [All assignment types](/bigquery/docs/reservations-workload-management#assignments) | [All assignment types](/bigquery/docs/reservations-workload-management#assignments) | On-demand pricing doesn't support assignments |
| **[Managed disaster recovery](/bigquery/docs/managed-disaster-recovery)** | No access to [managed disaster recovery](/bigquery/docs/managed-disaster-recovery) | No access to [managed disaster recovery](/bigquery/docs/managed-disaster-recovery) | [Managed disaster recovery](/bigquery/docs/managed-disaster-recovery) | No access to [managed disaster recovery](/bigquery/docs/managed-disaster-recovery) |
| **[Data export](/bigquery/docs/export-intro)** | No access to [exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [Spanner](/bigquery/docs/export-to-spanner), or [AlloyDB](/bigquery/docs/export-to-alloydb) | [Exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [Spanner](/bigquery/docs/export-to-spanner) or [AlloyDB](/bigquery/docs/export-to-alloydb) | [Exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [Spanner](/bigquery/docs/export-to-spanner) or [AlloyDB](/bigquery/docs/export-to-alloydb) | No access to [exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [Spanner](/bigquery/docs/export-to-spanner) or [AlloyDB](/bigquery/docs/export-to-alloydb) |

**Note:** BigQuery Enterprise Plus edition supports
[Assured Workloads platform controls](/assured-workloads/docs/supported-products)
for regulatory compliance regimes, including FedRAMP, CJIS, IL4, and ITAR.

### Analysis features

|  | **Standard** | **Enterprise** | **Enterprise Plus** | **On-demand pricing** |
| --- | --- | --- | --- | --- |
| **[Data sharing](/bigquery/docs/analytics-hub-introduction)** | [Entity resolution framework](/bigquery/docs/entity-resolution-intro)  [Publish and subscribe to datasets](/bigquery/docs/analytics-hub-introduction)  [Data clean room subscriptions](/bigquery/docs/data-clean-rooms#subscriber_workflows)  [Egress controls](/bigquery/docs/analytics-hub-introduction#data_egress) | [Entity resolution framework](/bigquery/docs/entity-resolution-intro)  [Publish and subscribe to datasets](/bigquery/docs/analytics-hub-introduction)  [Data clean room subscriptions](/bigquery/docs/data-clean-rooms#subscriber_workflows)  [Egress controls](/bigquery/docs/analytics-hub-introduction#data_egress) | [Entity resolution framework](/bigquery/docs/entity-resolution-intro)  [Publish and subscribe to datasets](/bigquery/docs/analytics-hub-introduction)  [Data clean room subscriptions](/bigquery/docs/data-clean-rooms#subscriber_workflows)  [Egress controls](/bigquery/docs/analytics-hub-introduction#data_egress) | [Entity resolution framework](/bigquery/docs/entity-resolution-intro)  [Publish and subscribe to datasets](/bigquery/docs/analytics-hub-introduction)  [Data clean room subscriptions](/bigquery/docs/data-clean-rooms#subscriber_workflows)  [Egress controls](/bigquery/docs/analytics-hub-introduction#data_egress) |
| **[Materialized views](/bigquery/docs/materialized-views-intro)** | [Query existing materialized views directly](/bigquery/docs/materialized-views-use#query) | [Create materialized views](/bigquery/docs/materialized-views-create)  [Automatic refresh of materialized views](/bigquery/docs/materialized-views-manage#automatic-refresh)  [Manual refresh of materialized views](/bigquery/docs/materialized-views-manage#manual-refresh)  [Direct query of materialized views](/bigquery/docs/materialized-views-use#query)  [Smart tuning](/bigquery/docs/materialized-views-use#smart_tuning) | [Create materialized views](/bigquery/docs/materialized-views-create)  [Automatic refresh of materialized views](/bigquery/docs/materialized-views-manage#automatic-refresh)  [Manual refresh of materialized views](/bigquery/docs/materialized-views-manage#manual-refresh)  [Direct query of materialized views](/bigquery/docs/materialized-views-use#query)  [Smart tuning](/bigquery/docs/materialized-views-use#smart_tuning) | [Create materialized views](/bigquery/docs/materialized-views-create)  [Automatic refresh of materialized views](/bigquery/docs/materialized-views-manage#automatic-refresh)  [Manual refresh of materialized views](/bigquery/docs/materialized-views-manage#manual-refresh)  [Direct query of materialized views](/bigquery/docs/materialized-views-use#query)  [Smart tuning](/bigquery/docs/materialized-views-use#smart_tuning) |
| **[Cached results](/bigquery/docs/cached-results)** | [Single-user caching](/bigquery/docs/cached-results) | [Cross-user caching](/bigquery/docs/cached-results#cross-user-caching) | [Cross-user caching](/bigquery/docs/cached-results#cross-user-caching) | [Single-user caching](/bigquery/docs/cached-results) |
| **[Continuous queries](/bigquery/docs/continuous-queries-introduction)** | No access to [continuous queries](/bigquery/docs/continuous-queries-introduction) | [Continuous queries](/bigquery/docs/continuous-queries-introduction) | [Continuous queries](/bigquery/docs/continuous-queries-introduction) | No access to [continuous queries](/bigquery/docs/continuous-queries-introduction) |
| **[Search](/bigquery/docs/search-index)** | Access to the [`SEARCH` function](/bigquery/docs/reference/standard-sql/search_functions#search) without access to [search indexes](/bigquery/docs/search-index) | [Query acceleration with search indexes](/bigquery/docs/search-index) | [Query acceleration with search indexes](/bigquery/docs/search-index) | [Query acceleration with search indexes](/bigquery/docs/search-index) |
| **[Vector search](/bigquery/docs/vector-search-intro)** | Access to the [`VECTOR_SEARCH` function](/bigquery/docs/reference/standard-sql/search_functions#vector_search) without access to [vector indexes](/bigquery/docs/vector-index) | [Query acceleration with vector indexes](/bigquery/docs/vector-index) | [Query acceleration with vector indexes](/bigquery/docs/vector-index) | [Query acceleration with vector indexes](/bigquery/docs/vector-index) |
| **[Unstructured data](/bigquery/docs/object-table-introduction)** | Run SQL queries on object tables | Perform ML inference on object tables using remote models:  - [Google models hosted in Gemini Enterprise Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) - [Cloud AI services](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) - [Custom models deployed to Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https) | Perform ML inference on object tables using remote models:  - [Google models hosted in Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) - [Cloud AI services](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) - [Custom models deployed to Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https) | Perform ML inference on object tables using remote models:  - [Google models hosted in Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model) - [Cloud AI services](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-service) - [Custom models deployed to Agent Platform](/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model-https) |
| **[Multi-cloud analytics](/bigquery/docs/omni-introduction)** | Not available | [BigQuery Omni support](/bigquery/docs/omni-introduction) | Not available | [BigQuery Omni support](/bigquery/docs/omni-introduction) |
| **[Integrated machine learning](/bigquery/docs/bqml-introduction)** | No access to [BigQuery ML](/bigquery/docs/bqml-introduction) | [BigQuery ML](/bigquery/docs/bqml-introduction) | [BigQuery ML](/bigquery/docs/bqml-introduction) | [BigQuery ML](/bigquery/docs/bqml-introduction) |
| **[Workload management](/bigquery/docs/reservations-intro)** | Users cannot set the [maximum concurrency target](/bigquery/docs/query-queues#set_the_maximum_concurrency_target) | Advanced workload management ([idle capacity sharing](/bigquery/docs/slots#idle_slots), [target concurrency](/bigquery/docs/query-queues)) | Advanced workload management ([idle capacity sharing](/bigquery/docs/slots#idle_slots), [target concurrency](/bigquery/docs/query-queues)) | On-demand users don't have access to Advanced workload management |
| **[Supported assignment types](/bigquery/docs/reservations-assignments)** | `QUERY`,  `PIPELINE` | [All assignment types](/bigquery/docs/reservations-workload-management#assignments) | [All assignment types](/bigquery/docs/reservations-workload-management#assignments) | On-demand pricing doesn't support assignments |
| **[VPC Service Controls](/vpc-service-controls)** | No [VPC Service Controls Support](/vpc-service-controls/docs/supported-products#table_bigquery) | [VPC Service Controls Support](/vpc-service-controls/docs/supported-products#table_bigquery) | [VPC Service Controls Support](/vpc-service-controls/docs/supported-products#table_bigquery) | [VPC Service Controls Support](/vpc-service-controls/docs/supported-products#table_bigquery) |
| **[Data export](/bigquery/docs/export-intro)** | No access to [exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [exporting data to Spanner](/bigquery/docs/export-to-spanner), or [exporting data to AlloyDB for PostgreSQL](/bigquery/docs/export-to-alloydb) | [Exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [exporting data to Spanner](/bigquery/docs/export-to-spanner), or [exporting data to AlloyDB for PostgreSQL](/bigquery/docs/export-to-alloydb) | [Exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [exporting data to Spanner](/bigquery/docs/export-to-spanner), or [exporting data to AlloyDB for PostgreSQL](/bigquery/docs/export-to-alloydb) | No access to [exporting data to Bigtable](/bigquery/docs/export-to-bigtable), [exporting data to Spanner](/bigquery/docs/export-to-spanner), or [exporting data to AlloyDB for PostgreSQL](/bigquery/docs/export-to-alloydb) |
| **[Storage encryption](/bigquery/docs/encryption-at-rest)** | [Google-owned and Google-managed encryption keys](/bigquery/docs/encryption-at-rest) | [Customer-managed keys (CMEK)](/bigquery/docs/customer-managed-encryption)  [Google-owned and Google-managed encryption keys](/bigquery/docs/encryption-at-rest) | [Customer-managed keys (CMEK)](/bigquery/docs/customer-managed-encryption)  [Google-owned and Google-managed encryption keys](/bigquery/docs/encryption-at-rest) | [Customer-managed keys (CMEK)](/bigquery/docs/customer-managed-encryption)  [Google-owned and Google-managed encryption keys](/bigquery/docs/encryption-at-rest) |
| **[Fine-grained security controls](/bigquery/docs/data-governance)** | No access to fine-grained security controls | [Column-level access control](/bigquery/docs/column-level-security-intro)  [Row-level security](/bigquery/docs/row-level-security-intro)  [Dynamic data masking](/bigquery/docs/column-data-masking-intro)  [Custom data masking](/bigquery/docs/user-defined-functions#custom-mask) | [Column-level access control](/bigquery/docs/column-level-security-intro)  [Row-level security](/bigquery/docs/row-level-security-intro)  [Dynamic data masking](/bigquery/docs/column-data-masking-intro)  [Custom data masking](/bigquery/docs/user-defined-functions#custom-mask) | [Column-level access control](/bigquery/docs/column-level-security-intro)  [Row-level security](/bigquery/docs/row-level-security-intro)  [Dynamic data masking](/bigquery/docs/column-data-masking-intro)  [Custom data masking](/bigquery/docs/user-defined-functions#custom-mask) |
| **[BigQuery Graph](/bigquery/docs/graph-overview)** | No access to [BigQuery Graph](/bigquery/docs/graph-overview) | [BigQuery Graph](/bigquery/docs/graph-overview) | [BigQuery Graph](/bigquery/docs/graph-overview) | Create graphs, call [`GRAPH_EXPAND`](/bigquery/docs/reference/standard-sql/graph-sql-queries#graph_expand), and [use measures](/bigquery/docs/graph-measures). No support for GQL queries. |

**Note:** BigQuery [automatically encrypts all data](/bigquery/docs/encryption-at-rest)
at rest. By default, Google manages the encryption keys used to protect your
data. You can also use [customer-managed encryption keys
(CMEK)](/bigquery/docs/customer-managed-encryption) in the Enterprise
edition and Enterprise Plus edition.

## What's next

- For more information on slots autoscaling, see [Introduction to slots autoscaling](/bigquery/docs/slots-autoscaling-intro).
- For more information on reservations, see [Introduction to Reservations](/bigquery/docs/reservations-intro).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
