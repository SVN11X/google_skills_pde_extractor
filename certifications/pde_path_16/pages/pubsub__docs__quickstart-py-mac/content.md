# Build a one-to-many Pub/ Sub system Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/pubsub/docs/quickstart-py-mac

- On this page
- [System overview](#system_overview)
- [Before you begin](#before_you_begin)
  - [Install Python](#install_python)
- [Set up your Pub/Sub project](#set_up_your_pubsub_project)
- [Create a Pub/Sub topic](#create_a_pubsub_topic)
- [Create Pub/Sub subscriptions](#create_a_pubsub_subscription)
  - [Subscription 1](#subscription-1)
  - [Subscription 2](#subscription-2)
- [Build the one-to-many system](#build_the_one-to-many_system)
  - [Download the publisher and subscriber code](#download_the_publisher_and_subscriber_code)
  - [Set up three terminals](#set_up_three_terminals)
- [Start the apps and observe message flow](#start_the_apps_and_observe_message_flow)
  - [Start the Subscriber 1 application](#start_the_subscriber_1_application)
  - [Start the Publisher application](#start_the_publisher_application)
  - [Start the Subscriber 2 application](#start_the_subscriber_2_application)
- [How did it go?](#how-did-it-go)
- [Clean up](#clean_up)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Pub/Sub](https://docs.cloud.google.com/pubsub/docs)
- [Guides](https://docs.cloud.google.com/pubsub/docs/overview)

Was this helpful?


# Build a one-to-many Pub/Sub system Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [System overview](#system_overview)
- [Before you begin](#before_you_begin)
  - [Install Python](#install_python)
- [Set up your Pub/Sub project](#set_up_your_pubsub_project)
- [Create a Pub/Sub topic](#create_a_pubsub_topic)
- [Create Pub/Sub subscriptions](#create_a_pubsub_subscription)
  - [Subscription 1](#subscription-1)
  - [Subscription 2](#subscription-2)
- [Build the one-to-many system](#build_the_one-to-many_system)
  - [Download the publisher and subscriber code](#download_the_publisher_and_subscriber_code)
  - [Set up three terminals](#set_up_three_terminals)
- [Start the apps and observe message flow](#start_the_apps_and_observe_message_flow)
  - [Start the Subscriber 1 application](#start_the_subscriber_1_application)
  - [Start the Publisher application](#start_the_publisher_application)
  - [Start the Subscriber 2 application](#start_the_subscriber_2_application)
- [How did it go?](#how-did-it-go)
- [Clean up](#clean_up)
- [What's next](#whats_next)

This tutorial walks you through setting up a set of applications that
communicate by sending messages through Pub/Sub rather than
synchronous RPCs. By decoupling applications, messaging:

- Makes applications more robust
- Might simplify development

For example, the caller (publisher) does not need the receiver (subscriber) to
be up and available. The publisher sends a message to Pub/Sub.
The publisher doesn't need to know which and how many subscriber applications
need to receive the message. As a result, the service can be relied upon to
deliver the message to one or more subscriber applications whenever they are
available.

### System overview

In this tutorial, you start a publisher application that sends
a "Hello, World!" message to two subscribers using [one-to-many](/pubsub/docs/pubsub-basics#choose_a_publish_and_subscribe_pattern) communication,
as illustrated in the following diagram:

The two subscriber applications use the same code, but you start them
at different times. This process demonstrates how
Pub/Sub enables asynchronous communication. To build this
system, you complete the following steps:

1. Create an IAM service account that the applications
   use for authentication.
2. Set up IAM permissions.
3. Create a Pub/Sub topic and a subscription.
4. Start three independent applications: one publisher and two subscribers.

## Before you begin

- Sign in to your Google Cloud account. If you're new to
  Google Cloud, [create an account](https://console.cloud.google.com/freetrial) to evaluate how our products perform in
  real-world scenarios. New customers also get $300 in free credits to
  run, test, and deploy workloads.
- [Install](/sdk/docs/install) the Google Cloud CLI.
- If you're using an external identity provider (IdP), you must first
  [sign in to the gcloud CLI with your federated identity](/iam/docs/workforce-log-in-gcloud).
- To [initialize](/sdk/docs/initializing) the gcloud CLI, run the following command:

  ```
  gcloud init
  ```
- [Create or select a Google Cloud project](https://cloud.google.com/resource-manager/docs/creating-managing-projects).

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
  - Create a Google Cloud project:

    ```
    gcloud projects create PROJECT_ID
    ```

    Replace `PROJECT_ID` with a name for the Google Cloud project you are creating.
  - Select the Google Cloud project that you created:

    ```
    gcloud config set project PROJECT_ID
    ```

    Replace `PROJECT_ID` with your Google Cloud project name.
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the Pub/Sub API, if it is not already enabled:

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  ```
  gcloud services enable pubsub.googleapis.com
  ```
- Create local authentication credentials for your user account:

  ```
  gcloud auth application-default login
  ```

  If an authentication error is returned, and you are using an external identity provider
  (IdP), confirm that you have
  [signed in to the gcloud CLI with your federated identity](/iam/docs/workforce-log-in-gcloud).
- Grant roles to your user account. Run the following command once for each of the following
  IAM roles:
  `roles/pubsub.publisher, roles/pubsub.subscriber`

  ```
  gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
  ```

  Replace the following:

  - `PROJECT_ID`: Your project ID.
  - `USER_IDENTIFIER`: The identifier for your user
    account. For example, `myemail@example.com`.
  - `ROLE`: The IAM role that you grant to your user account.

- [Install](/sdk/docs/install) the Google Cloud CLI.
- If you're using an external identity provider (IdP), you must first
  [sign in to the gcloud CLI with your federated identity](/iam/docs/workforce-log-in-gcloud).
- To [initialize](/sdk/docs/initializing) the gcloud CLI, run the following command:

  ```
  gcloud init
  ```
- [Create or select a Google Cloud project](https://cloud.google.com/resource-manager/docs/creating-managing-projects).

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
  - Create a Google Cloud project:

    ```
    gcloud projects create PROJECT_ID
    ```

    Replace `PROJECT_ID` with a name for the Google Cloud project you are creating.
  - Select the Google Cloud project that you created:

    ```
    gcloud config set project PROJECT_ID
    ```

    Replace `PROJECT_ID` with your Google Cloud project name.
- [Verify that billing is enabled for your Google Cloud project](/billing/docs/how-to/verify-billing-enabled#confirm_billing_is_enabled_on_a_project).
- Enable the Pub/Sub API, if it is not already enabled:

  **Roles required to enable APIs**

  To enable APIs, you need the `serviceusage.services.enable` permission. If you
  created the project, then you likely already have this permission through the
  Owner role (`roles/owner`). Otherwise, you can get this permission through the
  Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
  [Learn how to grant roles](/iam/docs/granting-changing-revoking-access).

  ```
  gcloud services enable pubsub.googleapis.com
  ```
- Create local authentication credentials for your user account:

  ```
  gcloud auth application-default login
  ```

  If an authentication error is returned, and you are using an external identity provider
  (IdP), confirm that you have
  [signed in to the gcloud CLI with your federated identity](/iam/docs/workforce-log-in-gcloud).
- Grant roles to your user account. Run the following command once for each of the following
  IAM roles:
  `roles/pubsub.publisher, roles/pubsub.subscriber`

  ```
  gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
  ```

  Replace the following:

  - `PROJECT_ID`: Your project ID.
  - `USER_IDENTIFIER`: The identifier for your user
    account. For example, `myemail@example.com`.
  - `ROLE`: The IAM role that you grant to your user account.

### Install Python

This tutorial uses the [Pub/Sub Client Libraries](/python/docs/reference/pubsub/latest), which requires
Python 3.7 or higher. Complete the instructions for [installing Python](/python/docs/setup).

## Set up your Pub/Sub project

To manage message flow between publishing and subscribing applications, you
create a topic and two different subscriptions.

## Create a Pub/Sub topic

Create a topic with the ID `hello_topic`:

```
gcloud pubsub topics create hello_topic
```

## Create Pub/Sub subscriptions

Create two subscriptions and attach them to your topic.

These subscriptions are a [StreamingPull](/pubsub/docs/pull#streamingpull) subscription, which is a
type of [pull](/pubsub/docs/subscriber#pull-subscription)
subscription.

### Subscription 1

Create a subscription with the ID `sub_one` and attach it to `hello_topic`.

```
gcloud pubsub subscriptions create sub_one --topic=hello_topic
```

### Subscription 2

Create a subscription with the ID `sub_two` and attach it to `hello_topic`.

```
gcloud pubsub subscriptions create sub_two --topic=hello_topic
```

## Build the one-to-many system

### Download the publisher and subscriber code

1. Download the Pub/Sub Python files
   needed for this tutorial.

   ```
    git clone https://github.com/googleapis/python-pubsub.git
   ```
2. Close any open terminals before proceeding.

### Set up three terminals

1. Start one terminal for each tutorial application (one publisher and two
   subscribers). For convenience, this tutorial calls these terminals:

   - *publisher* terminal
   - *sub\_one* terminal
   - *sub\_two* terminal**Note:** Make sure all three terminals are in the same directory relative to where
   you downloaded the Pub/Sub Python files in the previous step.
2. In the *publisher* terminal, create and activate a [Python virtual environment](/python/docs/setup#installing_and_using_virtualenv)
   named `pyenv-qs`.

   [Bash](#bash)[PowerShell](#powershell)

   ```
   python -m venv pyenv-qs
   source pyenv-qs/bin/activate
   ```

   ```
   py -m venv pyenv-qs
   .\pyenv-qs\Scripts\activate
   ```

   In the *sub\_one* and *sub\_two* terminals, run the following command:

   [Bash](#bash)[PowerShell](#powershell)

   ```
   source pyenv-qs/bin/activate
   ```

   ```
   .\pyenv-qs\Scripts\activate
   ```

   After you run the activate command, your command prompt includes the following
   value `(pyenv-qs) $`.
3. In the *publisher* terminal, install the Pub/Sub Python client library using `pip`:

   ```
   python -m pip install --upgrade google-cloud-pubsub
   ```
4. In all three terminals, set up an environment variable with your current
   project ID. This gcloud command determines your selected project ID
   and sets it as a variable:

   [Bash](#bash)[PowerShell](#powershell)

   ```
   export PROJECT=`gcloud config get-value project`
   ```

   ```
   $env:PROJECT=$(gcloud config get-value project)
   ```
5. In all three terminals, change to the project path that contains the sample code.

   ```
   cd python-pubsub/samples/snippets/quickstart/
   ```

## Start the apps and observe message flow

### Start the Subscriber 1 application

In the *sub\_one* terminal, start **Subscriber 1**:

[Bash](#bash)[PowerShell](#powershell)

```
python sub.py $PROJECT sub_one
```

```
py sub.py $env:PROJECT sub_one
```

Once started, this application opens a bidirectional streaming connection with
the server. Pub/Sub delivers messages over the stream.

### Start the Publisher application

In the *publisher* terminal, start the **Publisher** application:

[Bash](#bash)[PowerShell](#powershell)

```
python pub.py $PROJECT hello_topic
```

```
py pub.py $env:PROJECT hello_topic
```

After the publisher application starts, the Pub/Sub system does
the following:

- The **Publisher** application sends a "Hello, World!" message to
  Pub/Sub while remaining unaware of any existing
  subscriptions. The server also assigns a message ID.
- The **Subscriber 1** application receives the "Hello, World!" message, prints
  it, and sends an acknowledgment to Pub/Sub.
- The **Publisher** application prints the acknowledgment. The acknowledgment
  tells Pub/Sub that the message has been processed
  successfully and does not need to be re-sent to this or any other
  *sub\_one* subscriber.

Pub/Sub removes the message from *sub\_one*.

### Start the Subscriber 2 application

In the *sub\_two* terminal, start **Subscriber 2**:

[Bash](#bash)[PowerShell](#powershell)

```
python sub.py $PROJECT sub_two
```

```
py sub.py $env:PROJECT sub_two
```

This subscriber receives messages delivered to the *sub\_two* subscription.
**Subscriber 2** reuses the `sub.py` script. The difference is that **Subscriber
2** isn't started until after the Publisher has sent the message to the topic
and subscriptions. If **Publisher** were calling **Subscriber 2** directly, the
publishing application would either have to wait until **Subscriber 2** comes up
or it would have to time out. Pub/Sub manages this process by
effectively saving the message for **Subscriber 2**.

You are now ready to develop with Pub/Sub!

## How did it go?

**Great!**
What did you like about the quickstart? What could
we have done better?
[Let us know!](#).


**We're sorry to hear that.**
[Let us know what went wrong](#). We'll want to fix it.

Additional resources and links are available on the
[Pub/Sub support page](/pubsub/docs/support).

## Clean up

1. Stop all running applications.
2. Delete the sample code directory from your local environment.
3. Delete the topic.

   ```
   gcloud pubsub topics delete hello_topic
   ```
4. Delete the subscriptions.

   ```
   gcloud pubsub subscriptions delete sub_one
   ```

   ```
   gcloud pubsub subscriptions delete sub_two
   ```
5. Shut down the tutorial project in the [IAM & admin](https://console.cloud.google.com/iam-admin/settings)
   section of the Google Cloud console.
6. Optional: Revoke the authentication credentials that you created, and delete the local
   credential file.

   ```
   gcloud auth application-default revoke
   ```
7. Optional: Revoke credentials from the gcloud CLI.

   ```
   gcloud auth revoke
   ```

## What's next

Here are some things that you can try:

- Examine the tutorial's `pub.py` and `sub.py` code and browse other
  Pub/Sub samples on [GitHub](https://github.com/googleapis/python-pubsub/blob/main/samples/snippets/quickstart/). As an exercise, create a version of
  `pub.py` that publishes the local time every second.
- Learn to [batch messages](/pubsub/docs/batch-messaging).
- Using [Push](/pubsub/docs/push) subscriptions, receive messages that
  trigger [App Engine endpoints](/appengine/docs/flexible/python/writing-and-responding-to-pub-sub-messages)
  or [Cloud Functions](/functions/docs/tutorials/pubsub#triggering_the_function).
- Retrieve previously acknowledged messages using [replay](/pubsub/docs/replay-overview).
  By default, Pub/Sub removes acknowledged messages from
  subscriptions. In this tutorial, for instance, you wouldn't be able to
  rerun `sub.py` to receive the "Hello, World!" message again. The replay
  feature lets you set up subscriptions so that you can receive messages
  after they have been acknowledged.
- Get started with client libraries in [other languages](/pubsub/docs/publish-receive-messages-client-library).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-26 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-26 UTC."],[],[]]
