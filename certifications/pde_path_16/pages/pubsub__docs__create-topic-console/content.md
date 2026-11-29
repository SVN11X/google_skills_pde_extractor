# Publish and receive messages in Pub/ Sub using the Google Cloud console Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/pubsub/docs/create-topic-console

- On this page
- [Before you begin](#before-you-begin)
- [Create a topic](#create_a_topic)
- [Add a second subscription](#add_a_second_subscription)
- [Publish a message to the topic](#publish_a_message_to_the_topic)
- [Pull the messages from the subscription](#pull_the_messages_from_the_subscription)
- [Clean up](#clean-up)
- [What's next](#whats-next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Pub/Sub](https://docs.cloud.google.com/pubsub/docs)
- [Guides](https://docs.cloud.google.com/pubsub/docs/overview)

Was this helpful?


- On this page
- [Before you begin](#before-you-begin)
- [Create a topic](#create_a_topic)
- [Add a second subscription](#add_a_second_subscription)
- [Publish a message to the topic](#publish_a_message_to_the_topic)
- [Pull the messages from the subscription](#pull_the_messages_from_the_subscription)
- [Clean up](#clean-up)
- [What's next](#whats-next)

# Publish and receive messages in Pub/Sub using the Google Cloud console Stay organized with collections Save and categorize content based on your preferences.

This page shows you how to perform basic tasks in Pub/Sub using the
Google Cloud console.

---

To follow step-by-step guidance for this task directly in the
Google Cloud console, click **Guide me**:

[Guide me](https://console.cloud.google.com/freetrial?redirectPath=/home/dashboard?tutorial=pubsub--publish_receive_messages_console)

---

## Before you begin

- Sign in to your Google Cloud account. If you're new to
  Google Cloud, [create an account](https://console.cloud.google.com/freetrial) to evaluate how our products perform in
  real-world scenarios. New customers also get $300 in free credits to
  run, test, and deploy workloads.
- In the Google Cloud console, on the project selector page,
  select or create a Google Cloud project.

  **Roles required to select or create a project**
  - **Select a project**: Selecting a project doesn't require a specific
    IAM role—you can select any project that you've been
    granted a role on.
  - **Create a project**: To create a project, you need the Project Creator role
    (`roles/resourcemanager.projectCreator`), which contains the
    `resourcemanager.projects.create` permission. [Learn how to grant
    roles](/iam/docs/granting-changing-revoking-access).
  **Note**: If you don't plan to keep the
  resources that you create in this procedure, create a project instead of
  selecting an existing project. After you finish these steps, you can
  delete the project, removing all resources associated with the project.

  [Go to project selector](https://console.cloud.google.com/projectselector2/home/dashboard)
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the Pub/Sub API, if it is not already enabled.

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  [Enable the API](https://console.cloud.google.com/apis/enableflow?apiid=pubsub.googleapis.com)
- Make sure that you have the following role or roles on the project:
  Pub/Sub Admin

  #### Check for the roles
  1. In the Google Cloud console, go to the **IAM** page.

     [Go to IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project)
  2. Select the project.
  3. In the **Principal** column, find all rows that identify you or a group that
     you're included in. To learn which groups you're included in, contact your
     administrator.
  4. For all rows that specify or include you, check the **Role** column to see whether
     the list of roles includes the required roles.
  #### Grant the roles
  1. In the Google Cloud console, go to the **IAM** page.

     [Go to IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project)
  2. Select the project.
  3. Click person\_add **Grant access**.
  4. In the **New principals** field, enter your user identifier.
     This is typically the email address for a Google Account.
  5. Click **Select a role**, then search for the role.
  6. To grant additional roles, click add **Add
     another role** and add each additional role.
  7. Click **Save**.

- In the Google Cloud console, on the project selector page,
  select or create a Google Cloud project.

  **Roles required to select or create a project**
  - **Select a project**: Selecting a project doesn't require a specific
    IAM role—you can select any project that you've been
    granted a role on.
  - **Create a project**: To create a project, you need the Project Creator role
    (`roles/resourcemanager.projectCreator`), which contains the
    `resourcemanager.projects.create` permission. [Learn how to grant
    roles](/iam/docs/granting-changing-revoking-access).
  **Note**: If you don't plan to keep the
  resources that you create in this procedure, create a project instead of
  selecting an existing project. After you finish these steps, you can
  delete the project, removing all resources associated with the project.

  [Go to project selector](https://console.cloud.google.com/projectselector2/home/dashboard)
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the Pub/Sub API, if it is not already enabled.

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  [Enable the API](https://console.cloud.google.com/apis/enableflow?apiid=pubsub.googleapis.com)
- Make sure that you have the following role or roles on the project:
  Pub/Sub Admin

  #### Check for the roles
  1. In the Google Cloud console, go to the **IAM** page.

     [Go to IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project)
  2. Select the project.
  3. In the **Principal** column, find all rows that identify you or a group that
     you're included in. To learn which groups you're included in, contact your
     administrator.
  4. For all rows that specify or include you, check the **Role** column to see whether
     the list of roles includes the required roles.
  #### Grant the roles
  1. In the Google Cloud console, go to the **IAM** page.

     [Go to IAM](https://console.cloud.google.com/projectselector/iam-admin/iam?supportedpurview=project)
  2. Select the project.
  3. Click person\_add **Grant access**.
  4. In the **New principals** field, enter your user identifier.
     This is typically the email address for a Google Account.
  5. Click **Select a role**, then search for the role.
  6. To grant additional roles, click add **Add
     another role** and add each additional role.
  7. Click **Save**.

## Create a topic

1. In the Google Cloud console, go to the **Pub/Sub**
   page.

   [Go to Pub/Sub](https://console.cloud.google.com/cloudpubsub/topicList)
2. In the **Topics** page, click **Create topic**.
3. In the window that opens, enter `MyTopic` in the **Topic ID** field.

   Leave the default values for the remaining options, and then click **Create**.

   You see the success message: `A new topic and a new subscription have been successfully created.`

   You have just created a topic called `MyTopic` and an associated default subscription `MyTopic-sub`.

## Add a second subscription

To add a second subscription to the topic you just created, complete these steps:

1. In the Google Cloud console, go to the **Pub/Sub subscriptions** page.

   [Go to Subscriptions](https://console.cloud.google.com/cloudpubsub/subscription/list)
2. In the **Subscriptions** page, click **Create subscription**.
3. Enter `MySub` in the
   **Subscription ID** field.
4. For **Select a Cloud Pub/Sub topic**, select the `MyTopic` topic from the drop-down menu.
5. Leave the default values for the remaining options.
6. Click **Create**.

   You see the success message: `Subscription successfully added.`

   The `MySub` subscription is now attached to the topic
   `MyTopic`. Pub/Sub delivers all messages sent to
   `MyTopic` to the `MySub` and `MyTopic-sub` subscriptions.

## Publish a message to the topic

1. In the Google Cloud console, go to the **Pub/Sub topics**
   page.

   [Go to Topics](https://console.cloud.google.com/cloudpubsub/topicList)
2. Click the `MyTopic` topic.
3. Click the
   **Topics**
   page and click `MyTopic`.
4. In the `MyTopic` page, click the **Messages** tab.
5. Click
   **Publish message**.
6. In the **Message body** window, enter `Hello World`.
7. Click **Publish**. A message displays at the bottom of the page that says "Message published" if the publish was successful.

## Pull the messages from the subscription

1. In the Google Cloud console, go to the **Pub/Sub subscriptions** page.

   [Go to Subscriptions](https://console.cloud.google.com/cloudpubsub/subscription/list)
2. In the **Messages** tab, click **Pull**.

You should see the message that you just published. The message has
the data, `Hello World`, and the time when the message was
published.

When using the Google Cloud console, an individual pull for a low
message volume can often return zero messages. If you do not see messages, click
**Pull** multiple times to issue multiple pull requests. This is not an issue
with the [Pub/Sub Client Libraries](/pubsub/docs/publish-receive-messages-client-library).

## Clean up

To avoid incurring charges to your Google Cloud account for
the resources used on this page, follow these steps.

If you no longer need the topic and subscription you created, you
can delete them.

To delete the topic and subscription, complete these steps:

1. Go to the
   **Topics**
   page.
2. Check the checkbox next to `MyTopic` and click
   **Delete**.
3. Complete the steps in the confirmation window to permanently delete the
   topic.

Or you can [delete the project](https://console.cloud.google.com/cloud-resource-manager) that you created.

## What's next

- Learn more about the Pub/Sub [concepts](/pubsub/docs/overview)
  discussed in this page.
- Read the [basics of the Pub/Sub service](/pubsub/docs/pubsub-basics).
- Work through an [end-to-end example](/pubsub/docs/building-pubsub-messaging-system)
  of a Pub/Sub system.
- Try another Pub/Sub quickstart that
  uses [client libraries](/pubsub/docs/publish-receive-messages-client-library)
  or the [Google Cloud CLI](/pubsub/docs/publish-receive-messages-gcloud).
- Learn how to create [topics](/pubsub/docs/create-topic)
  and publish [messages](/pubsub/docs/publisher).
- [Choose](/pubsub/docs/subscriber) or [create](/pubsub/docs/create-subscription) a subscription.
- Learn more about [Pub/Sub APIs](/pubsub/docs/reference/service_apis_overview).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-26 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-26 UTC."],[],[]]
