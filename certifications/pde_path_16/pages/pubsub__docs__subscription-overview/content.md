# Subscription overview Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/pubsub/docs/subscription-overview

- On this page
- [Subscription workflow](#subscription_workflow)
- [Types of subscriptions](#push_pull)
- [Default subscription properties](#default_properties)
- [Subscription expiry](#lifecycle)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Pub/Sub](https://docs.cloud.google.com/pubsub/docs)
- [Guides](https://docs.cloud.google.com/pubsub/docs/overview)


# Subscription overview Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [Subscription workflow](#subscription_workflow)
- [Types of subscriptions](#push_pull)
- [Default subscription properties](#default_properties)
- [Subscription expiry](#lifecycle)
- [What's next](#whats_next)

**Key Point:** Learn about the basic workflow and
properties for a Pub/Sub subscription.

To receive messages published to a topic, you must create a subscription to that
topic. Only messages published to the topic after the subscription is created
are available to subscriber clients. The subscriber client receives and
processes the messages published to the topic. A topic can have multiple
subscriptions, but a given subscription belongs to a single topic.

The topic retention feature lets a subscription attached to a topic seek back
in time and replay previously published messages. You can learn more about the
feature in the topic [Replaying and purging messages](/pubsub/docs/replay-overview).

## Subscription workflow

1. After a message is sent to a subscriber, the subscriber must acknowledge the
   message.
2. If a message is sent out for delivery and a subscriber is yet to acknowledge
   it, the message is called outstanding.
3. Pub/Sub repeatedly attempts to deliver any message that is
   not yet acknowledged. However, Pub/Sub tries not to deliver
   an outstanding message to any other subscriber on the same subscription.
4. The subscriber has a configurable, limited amount of time, known as the
   `ackDeadline`, to acknowledge the outstanding message. After the deadline
   passes, the message is no longer considered outstanding, and
   Pub/Sub attempts to redeliver the message.

## Types of subscriptions

When you create a subscription, you must specify the type of message delivery.
Pub/Sub offers the following types of subscriptions:

- **Pull subscriptions** use a subscriber client to request messages from the
  Pub/Sub server.
- **Push subscriptions** use the Pub/Sub server to initiate
  requests to your subscriber application to deliver messages.
- **Export subscriptions** export your messages directly to a Google Cloud
  resource. These subscriptions include the following:

  - **BigQuery subscriptions** export data to a
    BigQuery table.
  - **Bigtable subscriptions**
    ([Preview](https://cloud.google.com/products#product-launch-stages))
    export data to a Bigtable table.
  - **Cloud Storage subscriptions** export data to a Cloud Storage
    bucket.

To choose the correct subscription for your business requirements, see
[Choose a subscription type](/pubsub/docs/subscriber). You can [update the
type of message delivery](/pubsub/docs/manage-subscriptions) for a subscription
at any time after its creation.

## Default subscription properties

By default, Pub/Sub offers at-least-once delivery with no
ordering guarantees on all subscription types. Alternatively, if messages have
the same ordering key and are in the same region, you can enable [message
ordering](/pubsub/docs/ordering). After you set the message ordering property,
the Pub/Sub service delivers messages with the same ordering key
and in the order that the Pub/Sub service receives the messages.

Pub/Sub also supports [exactly-once delivery](/pubsub/docs/exactly-once-delivery).

In general, Pub/Sub delivers each message once and in the order
in which it was published. However, messages may sometimes be delivered out of
order or more than once. Pub/Sub might redeliver a message even
after an acknowledgment request for the message returns successfully. This
redelivery can be caused by issues such as server-side restarts or client-side
issues. Thus, although rare, any message can be redelivered at any time.

Accommodating more-than-once delivery requires your subscriber to be
[idempotent](https://en.wikipedia.org/wiki/Idempotence#Computer_science_meaning)
when processing messages.

## Subscription expiry

By default, subscriptions expire after 31 days of subscriber inactivity or if
there are no updates made to the subscription. Examples of subscriber activities
include open connections, active pulls, or successful pushes. If
Pub/Sub detects subscriber activity or an update to the
subscription properties, the subscription deletion clock restarts. Using
[subscription expiration](/pubsub/docs/subscription-properties#expiration_period) policies,
you can configure the inactivity duration or make the subscription persistent
regardless of activity. You can also
[delete](/pubsub/docs/delete-subscriptions) a subscription manually.

Although you can create a new subscription with the same name as a deleted one,
the new subscription has no relationship to the old one. Even if the deleted
subscription had many unacknowledged messages, a new subscription created with
the same name would have no backlog (no messages waiting for delivery) at the
time it's created.

## What's next

- Choose the [correct type of subscription](/pubsub/docs/subscriber) for your business requirements.
- Understand the workflow for each type of subscription:

  - [Pull](/pubsub/docs/pull)
  - [Push](/pubsub/docs/push)
  - [BigQuery](/pubsub/docs/bigquery)
  - [Cloud Storage](/pubsub/docs/cloudstorage)
- Read about the different [subscription properties](/pubsub/docs/subscription-properties).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-26 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-26 UTC."],[],[]]
