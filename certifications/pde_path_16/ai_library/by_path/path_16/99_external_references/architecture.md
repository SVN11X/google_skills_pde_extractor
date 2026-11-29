# architecture

- Module: External Documentation References (`external_references`)
- Submodule: `ext_architecture` (kind: `external_doc`, order: 1)
- Chunks: 19 | Kinds: page
- Sources: https://cloud.google.com/architecture/framework/cost-optimization, https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub

## [page] Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/framework/cost-optimization
ID: `6ba2ac0de53bcff6` | Provenance: `extracted_page`

# Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/architecture/framework/cost-optimization

- On this page
- [Evaluate workloads using an agent skill](#evaluate_workloads_using_an_agent_skill)
- [Core principles](#core_principles)
- [Contributors](#contributors)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Cloud Architecture Center](https://docs.cloud.google.com/architecture)

# Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [Evaluate workloads using an agent skill](#evaluate_workloads_using_an_agent_skill)
- [Core principles](#core_principles)
- [Contributors](#contributors)

Last reviewed 2026-10-28 UTC

To view the content in the cost optimization pillar on a single page or to
get a PDF output of the content, see
[View on one page](/architecture/framework/cost-optimization/printable).

The cost optimization pillar in the
[Google Cloud Well-Architected Framework](/architecture/framework)
describes principles and recommendations to optimize the cost of your workloads
in Google Cloud.

The intended audience includes the following:

- CTOs, CIOs, CFOs, and other executives who are responsible for strategic
  cost management.
- Architects, developers, administrators, and operators who make decisions
  that affect cost at all the stages of an organization's cloud journey.

## [page] Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/framework/cost-optimization
ID: `54f09902deaf1f27` | Provenance: `extracted_page`

The cost models for on-premises and cloud workloads differ significantly.
On-premises IT costs include capital expenditure (CapEx) and operational
expenditure (OpEx). On-premises hardware and software assets are acquired and
the acquisition costs are
[depreciated](https://en.wikipedia.org/wiki/Depreciation)
over the operating life of the assets. In the cloud, the costs for most cloud
resources are treated as OpEx, where costs are incurred when the cloud resources
are consumed. This fundamental difference underscores the importance of the
following core principles of cost optimization.

**Note:** You might be able to classify the cost of some Google Cloud services (like
Compute Engine sole-tenant nodes) as capital expenditure. For more
information, see
[Sole-tenancy accounting FAQ](/compute/docs/nodes/sole-tenancy-accounting-faq).

For cost optimization principles and recommendations that are specific to AI and ML workloads, see
[AI and ML perspective: Cost optimization](/architecture/framework/perspectives/ai-ml/cost-optimization)
in the Well-Architected Framework.

## Evaluate workloads using an agent skill

To enable AI agents to evaluate your cloud workloads against the principles and
recommendations in this pillar, use the
[`google-cloud-waf-cost-optimization`](https://github.com/google/skills/tree/main/skills/cloud/google-cloud-waf-cost-optimization)
skill, which is available in the Google Agent Skills repository in GitHub.

To install the skill, run the following command in your agent's client or
terminal:

```
npx skills add google/skills --skill google-cloud-waf-cost-optimization
```

When prompted, specify the AI agents for which you want to install the skill and
set the installation scope (project or global).

## [page] Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/framework/cost-optimization
ID: `ce4d7ce067648d94` | Provenance: `extracted_page`

If you've already installed the skill, you can update it to the latest version
by running the following command:

```
npx skills update
```

**Note:** If `npx` is not available in your environment, install
[Node.js](https://nodejs.org/en/download), which includes `npm` and `npx`.

## Core principles

The recommendations in the cost optimization pillar of the Well-Architected Framework
are mapped to the following core principles:

- [**Align cloud spending with business
  value**](/architecture/framework/cost-optimization/align-cloud-spending-business-value):
  Ensure that your cloud resources deliver measurable business value by
  aligning IT spending with business objectives.
- [**Foster a culture of cost
  awareness**](/architecture/framework/cost-optimization/foster-culture-cost-awareness):
  Ensure that people across your organization consider the cost impact of
  their decisions and activities, and ensure that they have access to the cost
  information required to make informed decisions.
- [**Optimize resource
  usage**](/architecture/framework/cost-optimization/optimize-resource-usage):
  Provision only the resources that you need, and pay only for the resources
  that you consume.
- [**Optimize
  continuously**](/architecture/framework/cost-optimization/optimize-continuously):
  Continuously monitor your cloud resource usage and costs, and proactively
  make adjustments as needed to optimize your spending. This approach involves
  identifying and addressing potential cost inefficiencies before they become
  significant problems.

## [page] Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/framework/cost-optimization
ID: `e5e6047a2f6facb1` | Provenance: `extracted_page`

These principles are closely aligned with the core tenets of
[cloud FinOps](https://cloud.google.com/learn/what-is-finops).
FinOps is relevant to any organization, regardless of its size or maturity in
the cloud. By adopting these principles and following the related
recommendations, you can control and optimize costs throughout your journey in
the cloud.

## Contributors

Author: [Nicolas Pintaux](https://www.linkedin.com/in/nicolaspintaux) | Customer Engineer, Application Modernization Specialist

Other contributors:

## [page] Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/framework/cost-optimization
ID: `1bf6d4dedfcf95c8` | Provenance: `extracted_page`

- [Anuradha Bajpai](https://www.linkedin.com/in/anuradhabajpai) | Solutions Architect
- [Daniel Lees](https://www.linkedin.com/in/daniellees) | Cloud Security Architect
- [Eric Lam](https://www.linkedin.com/in/ericlam) | Head of Google Cloud FinOps
- [Fernando Rubbo](https://www.linkedin.com/in/fernandorubbo) | Cloud Solutions Architect
- [Filipe Gracio, PhD](https://www.linkedin.com/in/filipegracio) | Customer Engineer, AI/ML Specialist
- [Gary Harmson](https://www.linkedin.com/in/garyharmson) | Principal Architect
- [Jose Andrade](https://www.linkedin.com/in/jmandrade) | Customer Engineer, SRE Specialist
- [Kent Hua](https://www.linkedin.com/in/kenthua) | Solutions Manager
- [Kumar Dhanagopal](https://www.linkedin.com/in/kumardhanagopal) | Cross-Product Solution Developer
- [Marwan Al Shawi](https://www.linkedin.com/in/marwanalshawi) | Partner Customer Engineer
- [Radhika Kanakam](https://www.linkedin.com/in/radhika-kanakam-18ab876) | Program Lead, Google Cloud Well-Architected Framework
- [Samantha He](https://www.linkedin.com/in/samantha-he-05a98173) | Technical Writer
- [Steve McGhee](https://www.linkedin.com/in/stevemcghee) | Reliability Advocate
- [Sergei Lilichenko](https://www.linkedin.com/in/sergei-lilichenko) | Solutions Architect
- [Wade Holmes](https://www.linkedin.com/in/wholmes) | Global Solutions Director
- [Zach Seils](https://www.linkedin.com/in/zachseils) | Networking Specialist

[Next

Align spending with business value

arrow\_forward](/architecture/framework/cost-optimization/align-cloud-spending-business-value)

## [page] Well-Architected Framework: Cost optimization pillar Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/framework/cost-optimization
ID: `068dfe517aa26508` | Provenance: `extracted_page`

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-28 UTC.

[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-28 UTC."],[],[]]

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `a39dac9d8da9ef59` | Provenance: `extracted_page`

# Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub

- On this page
- [Overview of Pub/Sub](#overview_of_pub_sub)
- [Overview of Kafka](#overview_of_kafka)
- [Understanding the differences between Kafka and Pub/Sub](#understanding_the_differences_between_kafka_and_pub_sub)
  - [Comparing features](#comparing_features)
  - [Understanding Pub/Sub message storage and replay](#understanding_pub_sub_message_storage_and_replay)
  - [Built-in failsafe with dead-letter topics](#built-in_failsafe_with_dead-letter_topics)
  - [Deduplicating messages in Pub/Sub using Dataflow](#deduplicating_messages_in_pub_sub_using_dataflow)
  - [Message ordering in Pub/Sub](#message_ordering_in_pub_sub)
  - [Understanding responsibilities of self-hosted versus managed service](#understanding_responsibilities_of_self-hosted_versus_managed_service)
  - [Pub/Sub message size limits and workarounds](#pub_sub_message_size_limits_and_workarounds)
  - [Kafka and Pub/Sub cost comparison](#kafka_and_pub_sub_cost_comparison)
  - [Architecting for reliability](#architecting_for_reliability)
  - [Security and authentication](#security_and_authentication)
- [Planning your migration to Pub/Sub](#planning_your_migration_to_pub_sub)
  - [Phased migration using the Pub/Sub Kafka Connector](#phased_migration_using_the_pub_sub_kafka_connector)
  - [Monitoring Pub/Sub](#monitoring_pub_sub)
- [What's next](#whats_next)

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `fa8c648d7f73bdd4` | Provenance: `extracted_page`

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Pub/Sub](https://docs.cloud.google.com/pubsub/docs)
- [Guides](https://docs.cloud.google.com/pubsub/docs/overview)

Was this helpful?

# Migrate from Kafka to Pub/Sub Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [Overview of Pub/Sub](#overview_of_pub_sub)
- [Overview of Kafka](#overview_of_kafka)
- [Understanding the differences between Kafka and Pub/Sub](#understanding_the_differences_between_kafka_and_pub_sub)
  - [Comparing features](#comparing_features)
  - [Understanding Pub/Sub message storage and replay](#understanding_pub_sub_message_storage_and_replay)
  - [Built-in failsafe with dead-letter topics](#built-in_failsafe_with_dead-letter_topics)
  - [Deduplicating messages in Pub/Sub using Dataflow](#deduplicating_messages_in_pub_sub_using_dataflow)
  - [Message ordering in Pub/Sub](#message_ordering_in_pub_sub)
  - [Understanding responsibilities of self-hosted versus managed service](#understanding_responsibilities_of_self-hosted_versus_managed_service)
  - [Pub/Sub message size limits and workarounds](#pub_sub_message_size_limits_and_workarounds)
  - [Kafka and Pub/Sub cost comparison](#kafka_and_pub_sub_cost_comparison)
  - [Architecting for reliability](#architecting_for_reliability)
  - [Security and authentication](#security_and_authentication)
- [Planning your migration to Pub/Sub](#planning_your_migration_to_pub_sub)
  - [Phased migration using the Pub/Sub Kafka Connector](#phased_migration_using_the_pub_sub_kafka_connector)
  - [Monitoring Pub/Sub](#monitoring_pub_sub)
- [What's next](#whats_next)

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `e6cc855a5a7c9af7` | Provenance: `extracted_page`

This document is useful if you are considering migrating from self-managed
[Apache Kafka](https://kafka.apache.org/)
to
[Pub/Sub](/pubsub/docs),
because it can help you review and consider features, pricing, and use cases.
Each section identifies a common Kafka use case and offers practical guidance
for achieving the same capabilities in Pub/Sub.

## Overview of Pub/Sub

Pub/Sub is an asynchronous messaging service.
Pub/Sub decouples services that produce events from services that
process events. You can
[use Pub/Sub as messaging-oriented middleware or event ingestion and delivery for streaming analytics pipelines](/pubsub/docs/overview#scenarios).
In both scenarios, a publisher application creates and sends messages to a
topic. Subscriber applications create a subscription to a topic to receive
messages from it. A subscription is a named entity that represents an interest
in receiving messages on a particular topic.

Pub/Sub runs in all
[Google Cloud regions](https://cloud.google.com/about/locations).
Pub/Sub directs publisher traffic to the nearest Google Cloud data
center where data storage is allowed, as defined in the
[resource location restriction](/pubsub/docs/resource-location-restriction)
policy.

[Pub/Sub can integrate with many Google Cloud services](/pubsub/docs/overview#pubsub-integrations)
such as
[Dataflow](/dataflow),
[Cloud Storage](/storage),
and
[Cloud Run](/run/docs/triggering/pubsub-push).
You can configure these services to serve as data sources that can publish
messages to Pub/Sub, or as data sinks that can receive messages
from Pub/Sub.

## Overview of Kafka

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `9cae784ca05b50a4` | Provenance: `extracted_page`

Apache Kafka is an open source, distributed, event-streaming platform, and it
enables applications to publish, subscribe to, store, and process streams of
events. The Kafka server is run as a cluster of machines that client
applications interact with to read, write, and process events. You can use Kafka
to decouple applications, send and receive messages, track activities, aggregate
log data, and process streams.

Within the Kafka cluster, some nodes in the cluster are designated as brokers.
Brokers receive messages from producers and store them on disk. Stored messages
are organized by topic and partitioned across several different brokers in the
cluster. New events published to a topic are appended to the end of one of the
topic's partitions. Consumers can then fetch messages from brokers, which are
read from disk and sent to the consumer.

## Understanding the differences between Kafka and Pub/Sub

The following diagram shows the differences in scaling strategy between Kafka
and Pub/Sub:

In the preceding diagram, each *M* represents a message. Kafka brokers manage
multiple ordered partitions of messages, represented by the horizontal rows of
messages. Consumers read messages from a particular partition that has a
capacity based on the machine that hosts that partition. Pub/Sub
does not have partitions, and consumers instead read from a topic that
autoscales according to demand. You configure each Kafka topic with the number
of partitions that you require to handle the expected consumer load.
Pub/Sub scales automatically based on demand.

### Comparing features

The following table compares Apache Kafka features with Pub/Sub
features:

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `e04a67cf079bfce7` | Provenance: `extracted_page`

|  | Apache Kafka | Pub/Sub |
| --- | --- | --- |
| Message ordering | Yes within partitions | Yes within [topics](/pubsub/docs/ordering) |
| Message deduplication | Yes | Yes using [Dataflow](/dataflow/docs/concepts/streaming-with-cloud-pubsub#efficient_deduplication) |
| Push subscriptions | No | [Yes](/pubsub/docs/push) |
| Dead-letter queue  (unprocessable message queue) | As of version 2.0 | [Yes](/pubsub/docs/dead-letter-topics) |
| Transactions | Yes | No |
| Message storage | Limited only by available machine storage | [31 days](/pubsub/quotas#resource_limits). A topic can retain published messages, including acknowledged messages, for a maximum of 31 days. This is configurable by the [`message\_retention\_duration`](/pubsub/docs/reference/rpc/google.pubsub.v1#google.pubsub.v1.Topic.FIELDS.google.protobuf.Duration.google.pubsub.v1.Topic.message_retention_duration) property of the topic. |
| Message replay | Yes | [Yes](/pubsub/docs/replay-overview) |
| Locality | Local cluster can replicate using [MirrorMaker](https://cwiki.apache.org/confluence/pages/viewpage.action?pageId=27846330) | Global distributed service with [configurable message storage locations](/pubsub/docs/resource-location-restriction) |
| Logging and monitoring | Self-managed | Automated with [Cloud Logging](/logging) and [Cloud Monitoring](/monitoring) |
| Stream processing | Yes with [KSQL](https://ksqldb.io/) | Yes with [Dataflow](/dataflow) |

### Understanding Pub/Sub message storage and replay

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `392f09ed1089d773` | Provenance: `extracted_page`

By default, Pub/Sub
[retains unacknowledged messages for up to 7 days](/pubsub/quotas#resource_limits),
but you can configure Pub/Sub subscriptions
[to retain acknowledged messages](/pubsub/docs/reference/rest/v1/projects.subscriptions/create#body.request_body.FIELDS.retain_acked_messages) for up to 7 days too,
depending on the age of the oldest message (acknowledged or unacknowledged) in
the subscription.
By retaining acknowledged messages, you can replay some or all of those messages
based on a timestamp.
When you
[replay messages based on a timestamp](/pubsub/docs/replay-overview#seek_to_a_time)
, all messages that were received after the timestamp are marked as
unacknowledged. The unacknowledged messages are then redelivered.

You can
[create snapshots](/pubsub/docs/replay-overview#seek_to_a_snapshot)
of individual subscriptions on demand without needing to configure your
subscription in advance. For example, you can create a snapshot when deploying
new subscriber code because you might need to recover from unexpected or
erroneous acknowledgments.

### Built-in failsafe with dead-letter topics

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `c61fdfd7af35189d` | Provenance: `extracted_page`

Pub/Sub provides features similar to
[Kafka 2.0 error handling](https://www.confluent.io/blog/kafka-connect-deep-dive-error-handling-dead-letter-queues/)
and to how
[Kafka Connect](https://docs.confluent.io/platform/current/connect/index.html)
handles dead-letter topics.
To notify Pub/Sub that a message was delivered successfully,
subscribers to Pub/Sub topics can acknowledge messages that they
receive and process. If your subscribers are unable to process messages for
some time, Pub/Sub can
[automatically forward these messages to a dead-letter topic](/pubsub/docs/dead-letter-topics)
and store them for access later. You can
[configure the number of attempts that Pub/Sub makes to deliver the messages](/pubsub/docs/dead-letter-topics#setting-a-dead-letter-topic)
before it sends the message to the dead-letter topic.

### Deduplicating messages in Pub/Sub using Dataflow

Pub/Sub delivers each published message at least once for every
subscription. In general, accommodating more-than-once delivery requires your
subscriber to be
[idempotent](http://wikipedia.org/wiki/Idempotence#Computer_science_meaning)
when processing messages. If your existing subscribers are unable to operate
idempotently, then you can
[incorporate Dataflow to deduplicate messages](https://github.com/GoogleCloudPlatform/dataflow-pubsub-dedup).
If your subscribers see a high rate of duplicate messages, this can indicate
that they are not properly acknowledging messages, or that your acknowledgment
deadline is too short.

### Message ordering in Pub/Sub

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `b79124ab3b81f91f` | Provenance: `extracted_page`

If your Kafka subscriber applications rely on message ordering, you can support
this requirement in Pub/Sub when you use
[ordering keys](/pubsub/docs/ordering).
Currently, ordering is guaranteed for messages published in
[a given region](https://cloud.google.com/about/locations).
To take advantage of message ordering, ensure that your publishers and
subscribers use
[locational endpoints](/pubsub/docs/reference/service_apis_overview#service_endpoints)
to route your messages to the correct region.

### Understanding responsibilities of self-hosted versus managed service

The following table compares what feature is self-hosted with Kafka and
what feature is managed by Google by using Pub/Sub:

|  | Apache Kafka | Pub/Sub |
| --- | --- | --- |
| Availability | Manually deploy Kafka to additional locations | Deployed in all Google Cloud regions for high availability and low latency |
| Disaster recovery | Design and maintain your own backup and replication | Managed by Google |
| Infrastructure management | Manually deploy and operate virtual machines (VMs) or machines. You must maintain consistent versioning and patches. | Managed by Google |
| Capacity planning | Manually plan storage and compute needs in advance | Managed by Google |
| Support | None | 24-hour on-call staff and support available |

### Pub/Sub message size limits and workarounds

Kafka and Pub/Sub both perform well when handling large volumes
of small messages. Kafka places no hard limit on message size and lets you
configure the allowed message size, while
[Pub/Sub limits messages to 10 MB](/pubsub/quotas#resource_limits).
You can indirectly send larger payloads by first storing the object in
[Cloud Storage](/storage),
as shown in the following diagram:

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `316d39ff94df9f62` | Provenance: `extracted_page`

The preceding image shows that when the publisher stores the object in
Cloud Storage, it publishes a message containing the URL to that stored
object. When the subscriber receives the message containing the URL, it
downloads the file from Cloud Storage and continues processing as
usual.

### Kafka and Pub/Sub cost comparison

The way you estimate and manage costs in Pub/Sub is different
than in Kafka. The costs of a Kafka cluster on-premises or in cloud include the
cost of machines, disk, networking, inbound and outbound messages, as well as
the overhead costs of managing and maintaining these systems and their related
infrastructure. When managing a Kafka cluster, machines often need to be
manually upgraded and patched, cluster capacity often needs to be planned, and
implementing disaster recovery involves extensive planning and testing. You need
to infer and aggregate all these various costs to determine your true total cost
of ownership (TCO).

[Pub/Sub pricing](https://cloud.google.com/pubsub/pricing)
includes the data transfer from publishers and to subscribers, and the cost of
temporarily storing unacknowledged messages. You pay for exactly the resources
that you consume, automatically scaling its capacity according to the
requirements of your application and budget.

### Architecting for reliability

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `7260cbe39df7a0c8` | Provenance: `extracted_page`

Pub/Sub is a global managed service that runs in all
[Google Cloud regions](/docs/geography-and-regions).
Pub/Sub topics are global, meaning that they are visible and
accessible from any Google Cloud location. However, any given message is
stored in a single Google Cloud region that is closest to the publisher
and allowed by the resource location policy. Thus, a topic can have messages
stored in different regions throughout Google Cloud. Pub/Sub
is resistant to zonal outages. During a regional outage, messages stored in that
particular region might be inaccessible until service is restored. Depending on
your availability requirements, you can use
[locational service endpoints](/pubsub/docs/reference/service_apis_overview#service_endpoints)
to implement a failover policy if a regional outage occurs.

### Security and authentication

[Apache Kafka supports multiple authentication mechanisms](https://www.confluent.io/blog/apache-kafka-security-authorization-authentication-encryption/)
including client certificates-based authentication, Kerberos, LDAP, and username
and password. For authorization, Kafka supports using access control lists
(ACLs) to determine which producers and consumers have access to which topics.

Pub/Sub supports
[authentication](/pubsub/docs/authentication)
for Google Cloud user accounts and service accounts. Granular access
control to Pub/Sub topics and subscriptions is governed by
[Identity and Access Management (IAM)](/pubsub/docs/access-control)
in Google Cloud. Pub/Sub operations are
[rate limited](/pubsub/quotas#high-volume_operations)
when using user accounts. If you need to make high volume transactions, you can
use service accounts to interact with Pub/Sub.

## Planning your migration to Pub/Sub

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `12a8be7e9a0e2110` | Provenance: `extracted_page`

Any migration to Google Cloud begins with
[assessing your workloads](/solutions/migration-to-gcp-assessing-and-discovering-your-workloads)
and
[building your foundation](/solutions/migration-to-google-cloud-building-your-foundation).

### Phased migration using the Pub/Sub Kafka Connector

The
[Pub/Sub Kafka connector](https://github.com/googleapis/java-pubsub-group-kafka-connector)
lets you migrate your Kafka infrastructure to Pub/Sub in phases.

You can configure the Pub/Sub connector to forward all messages
on specific topics from Kafka to Pub/Sub. Then, you can update
individual subscriber applications to receive messages on those topics from
Pub/Sub, while your publisher applications continue to publish
messages to Kafka. This phased approach lets you update, test, and monitor
subscriber applications in an iterative way that minimizes risk of error and
downtime.

This section includes two diagrams that can help you visualize this process in
two distinct phases. The following diagram shows the configuration during the
migration phase:

In the preceding diagram, current subscribers continue to receive messages from
Kafka, and you update the subscribers one by one to receive messages from
Pub/Sub instead.

After all subscribers to a particular topic have been updated to receive
messages from Pub/Sub, you can then update the publisher
applications for that topic to publish messages to Pub/Sub. Then,
you can test and monitor the message flows end-to-end in order to verify the
setup.

The following diagram shows the configuration after all subscribers are
receiving messages from Pub/Sub:

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `d682f71ac065907e` | Provenance: `extracted_page`

Over time, all your publishers are updated to publish directly to
Pub/Sub, and then your migration is complete. Many teams use this
approach to update their applications in parallel. Kafka can coexist alongside
Pub/Sub for as long as needed in order to ensure a successful
migration.

### Monitoring Pub/Sub

During and after your migration from Kafka to Pub/Sub, it's
important to monitor your applications. Pub/Sub exports metrics by
using
[Cloud Monitoring](/monitoring),
which can help provide visibility into the performance, uptime, and overall
health of your applications. For example, you can ensure that your subscribers
are keeping up with the flow of messages by
[monitoring the number of undelivered messages](/pubsub/docs/monitoring#monitoring_the_backlog).
To monitor undelivered messages, you create alerts when the timestamp of the
oldest unacknowledged message extends beyond a certain threshold. You can also
monitor the health of the Pub/Sub service itself by
[monitoring the send request count metric](/pubsub/docs/monitoring#keeping_publishers_healthy)
and examining the response codes.

## What's next

- [Stream analytics with Pub/Sub](/solutions/stream-analytics).
- [Pub/Sub API reference](/pubsub/docs/apis).
- [Pub/Sub Monitoring documentation](/pubsub/docs/monitoring).
- [Architecting disaster recovery for cloud infrastructure outages](/solutions/disaster-recovery/architecture#pubsub).
- Explore reference architectures, diagrams, and best practices about Google Cloud.
  Take a look at our
  [Cloud Architecture Center](/architecture).

Was this helpful?

## [page] Migrate from Kafka to Pub/ Sub Stay organized with collections Save and categorize content based on your preferences.
Source: https://cloud.google.com/architecture/migrating-from-kafka-to-pubsub
ID: `ce468ccbf9144383` | Provenance: `extracted_page`

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-26 UTC.

[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-26 UTC."],[],[]]

