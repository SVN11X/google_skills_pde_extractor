# Implementing Least Privilege IAM Policy Bindings in Cloud Run [APPRUN]

- Module: Developing Applications with Cloud Run on Google Cloud: Fundamentals (`course_templates_559`)
- Submodule: `lab_564957` (kind: `lab`, order: 12)
- Chunks: 13 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/559/labs/564957

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `4b8615c8ec652a86` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/559/labs/564957

#### Checkpoints

Public Cloud Run Service

Check my progress

/ 25

Create service account

Check my progress

/ 25

Minimum balance log entry of 500

Check my progress

/ 25

Minimum balance log entry of 700

Check my progress

/ 25

Public Cloud Run Service

Check my progress

/ 25

Create service account

Check my progress

/ 25

Minimum balance log entry of 500

Check my progress

/ 25

Minimum balance log entry of 700

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

The principle of least privilege states that a resource should only have access to the exact set of resources it needs in order to function. For example, if a service is performing an automated database backup, the service should be restricted to read-only permissions on exactly one database. Similarly, if a service is only responsible for encrypting data, it should not have permissions for decrypting data.

In Cloud Run, if a service is deployed without specifying a service account, a default service account is used. The default service account used is the Compute Engine service account which has the broad Editor role on the project. Because of policy binding inheritance, this service account has read and write permissions on most resources in your project. While convenient, it's an inherent security risk as resources can be created, modified, or deleted with this service account.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `8105d9fe0068ec81` | Provenance: `extracted_page`

To mitigate this risk and implement the principle of least privilege, you should create a service account that serves as the service's identity, and grant the minimum set of permissions to the account that are required for the service's functionality.

### Objectives

In this lab, you learn to:

- Configure your environment and enable the Cloud Run API.
- Create and deploy a public Cloud Run service.
- Test the service with unauthenticated requests.
- Create a service account with minimum permissions.
- Use the gcloud CLI to authenticate with the service account, and invoke a Cloud Run service.
- Implement least privilege by granting the minimum set of permissions required to invoke a service on Cloud Run.

### Prerequisites

These labs are based on intermediate knowledge of Google Cloud. While the steps required are covered in the content, it would be helpful to have familiarity with any of the following products:

- IAM
- Cloud Run

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `dbb855f56d3995d3` | Provenance: `extracted_page`

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `af4454525ae50cc7` | Provenance: `extracted_page`

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Configure the environment

Set up environment variables in Cloud Shell to make the provisioning process more flexible.

1. Enable Cloud Run API:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `a90d765887afb86d` | Provenance: `extracted_page`

gcloud services enable run.googleapis.com
2. Create a LOCATION environment variable:

LOCATION={{{project\_0.default\_region|REGION}}}
3. Set the default Cloud Run region:

gcloud config set run/region $LOCATION

## Task 2. Create and deploy a public service

### Requirements

Quickway parking has a Cloud Run billing service that they would like to be made more secure. In this task, you:

- Deploy the *billing service* from an image.
- Test the service by invoking it without any authentication.

### Deploying with Cloud Run

The Quickway development team already has an image of the billing application available on Google Cloud.

1. Deploy the billing application image to Cloud Run:

gcloud run deploy billing-service \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --allow-unauthenticated
2. Assign the URL of the new service to an environment variable:

BILLING\_SERVICE\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service")
3. Invoke the service without any authorization:

curl -X POST -H "Content-Type: application/json" $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 100}'
   The service does not generate any output when invoked.
4. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
5. Click the link to the *billing-service*.
6. To view the service logs, click **Logs**.
7. Add the log filter `minBalance` to view the minimum balance received in the request made to the service.
8. From the left-hand menu, navigate to **Services** to go to the service details page.
9. Select the *billing-service* by checking the box to the left of the green check mark.
10. Click **Permissions**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `e9c5e2c43dc4c5cc` | Provenance: `extracted_page`

The Security team has spotted something in the security settings. Can you see what part of the above configuration has them so concerned?

Take a closer look at the authentication applied. Currently **anyone on the internet** can call the billing service. This is indicated by the *allUsers* identity that has the *Cloud Run Invoker* role.

When the Billing service was originally deployed, it used the `--allow-unauthenticated` permission, which means that the service is publicly accessible, and can be invoked without any authentication.

| Type | Permission | Description |
    | --- | --- | --- |
    | URL Access | `--allow-unauthenticated` | Make the service publicly accessible (Unauthenticated users can access it). |
    | Invoking Principal | allUsers | Allow the service to be invoked/triggered by anyone. |

By removing the `--allow-unauthenticated` permission you can use the Cloud Run default permissions to secure the service, or you can explicitly specify the `no-allow-unauthenticated` permission.

| Type | Permission | Description |
    | --- | --- | --- |
    | URL Access | `--no-allow-unauthenticated` | Secure the service with authentication (Only authenticated users can access it). |
    | Invoking Principal | none | Do not allow the service to be invoked/triggered by anyone. |

**Note:** Remember, with Google Cloud, always try to use least privilege permissions in your solution.

By making these changes, the Security team will be a lot happier with the overall design.

Click **Check my progress** to verify your performed task.

Deploy a public Cloud Run Service

## Task 3. Authenticating service requests

The team updates the application design to show how the changes will work:

The main changes are:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `8b89e33d7740f80d` | Provenance: `extracted_page`

- Remove unauthenticated public access to the *billing service*.
- Create a new service account with appropriate permissions to invoke the *billing service*.

### Update the service to require authentication

Now that you understand more about the permissions used with Cloud Run, correct the authentication permissions applied to the Billing service:

1. Delete the existing deployed service:

gcloud run services delete billing-service
2. If prompted, type **Y**, and then press **Enter**.
3. Redeploy the *billing service* with the `--no-allow-authenticated` permission:

gcloud run deploy billing-service \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --no-allow-unauthenticated

Redeploying the service means it no longer allows unauthenticated access at its service URL. In addition, the access permission to invoke the service has been removed.
4. Wait a few seconds, and then invoke the *billing service* again as before:

curl -X POST -H "Content-Type: application/json" $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 100}'

As expected, the output is a permissions error since the service now requires authentication.

### Grant permissions to the Billing Initiator service account

To invoke the *billing service* you will need an identity or service account with appropriate permissions, and bind that identity to the service.

**Note:** To enforce least-privilege IAM, the `Billing Initiator` (`billing-initiator`) service account has been pre-created in your project.

This can be done in the Google Cloud console, or with the gcloud command line interface. In this lab, you use the Google Cloud console to locate the pre-created service account and set up the new policy binding for the *billing service*.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `3a49f187b77a7711` | Provenance: `extracted_page`

1. In the Google Cloud console **Navigation menu** (), select **IAM & Admin > Service Accounts**.

You will see the pre-created `Billing Initiator` service account listed. Copy its email address (`billing-initiator@<PROJECT_ID>.iam.gserviceaccount.com`).
2. In the left-hand menu, select **IAM**.
3. Click **Grant Access**.
4. In the **New principals** field, paste the `Billing Initiator` service account email address.
5. To give the *Billing Initiator* service account permissions to invoke the *billing service*, select the **Select a role** drop-down, scroll the left side to `Cloud Run`, and then select the role `Cloud Run Invoker`.
6. Click **Save**.

The service account **Billing Initiator** now has the authorization to invoke a Cloud Run service, using an IAM policy binding on your project.

Click **Check my progress** to verify your performed task.

Create a service account

## Task 4. Invoke the service with authentication

Now that you have a service account with the appropriate permission, you can use it to invoke your Cloud Run service.

### Authenticate with gcloud

The first step is to set the service account in gcloud so it can be used to authenticate with the service.

1. In the Cloud Shell terminal menu, open a new shell in a separate tab by clicking **Add** ().

Execute the remaining commands of this task in this Cloud Shell window.
2. Get the service account identity email and save it in an environment variable:

BILLING\_INITIATOR\_EMAIL=$(gcloud iam service-accounts list --filter="Billing Initiator" --format="value(EMAIL)"); echo $BILLING\_INITIATOR\_EMAIL
3. In this Cloud Shell terminal, assign the URL of the *billing service* to an environment variable:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `d819435495fcd316` | Provenance: `extracted_page`

BILLING\_SERVICE\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service")
4. To authenticate gcloud using the service account, generate a key file:

gcloud iam service-accounts keys create key.json --iam-account=${BILLING\_INITIATOR\_EMAIL}
5. Authorize access to Cloud Run with a service account:

gcloud auth activate-service-account --key-file=key.json

### Invoke the service

1. Invoke the Cloud Run *billing service* with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 500}'
2. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
3. Click the link to the *billing-service*.
4. To view the service logs, click **Logs**.
5. Add the log filter `minBalance` to view the updated minimum balance received in the request made to the service.

Click **Check my progress** to verify your performed task.

Invoke a Cloud Run service with authentication

## Task 5. Implement least privilege

You've used a service account with the appropriate permissions to invoke a Cloud Run service that was previously accessible by anyone. But, have you used the absolute minimum privileges needed to call this specific service?

To determine if this is true, deploy a second billing service which we will assume should be accessible only by other internal private services, such as Cloud Scheduler.

Here's a diagram of this requirement:

### Deploy a second service

1. Open a third Cloud Shell terminal window or tab.
2. Create a LOCATION environment variable:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `af7ad981c60d527a` | Provenance: `extracted_page`

LOCATION={{{project\_0.default\_region|REGION}}}
3. To simulate a second service, deploy the billing application image to Cloud Run:

gcloud run deploy billing-service-2 \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --no-allow-unauthenticated
4. Assign the URL of the new service to an environment variable:

BILLING\_SERVICE\_2\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service-2")

### Invoke the second service with the service account identity

1. In this third Cloud Shell terminal, authorize access to Cloud Run with the same service account:

gcloud auth activate-service-account --key-file=key.json
2. Invoke the second Cloud Run service with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_2\_URL -d '{"userid": "1234", "minBalance": 900}'

Why was this successful!? It's because when you created the service account, the Cloud Run Invoker permissions were granted to this account on the project. Because of inheritance, resources in the project such as the two Cloud Run services inherit those permissions, and as a result, the service account can be used to invoke the services.

### Restrict service account permissions

To fully implement least privilege, the service account should only be granted permissions on the service that it needs.

In this subtask, you remove the permission previously granted to the service account on the project, and then add the appropriate permissions required to invoke the original billing service.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `c374921ccdc31c80` | Provenance: `extracted_page`

1. Switch to the first Cloud Shell terminal window.
2. In this Cloud Shell terminal, get the service account identity email and save it in an environment variable:

BILLING\_INITIATOR\_EMAIL=$(gcloud iam service-accounts list --filter="Billing Initiator" --format="value(EMAIL)"); echo $BILLING\_INITIATOR\_EMAIL
3. Remove the permission on the service account for the project:

gcloud projects remove-iam-policy-binding $GOOGLE\_CLOUD\_PROJECT \
   --member=serviceAccount:${BILLING\_INITIATOR\_EMAIL} \
   --role=roles/run.invoker \
   --condition=None
4. Add the permission to the service account on the *billing service*:

gcloud run services add-iam-policy-binding billing-service --region $LOCATION \
   --member=serviceAccount:${BILLING\_INITIATOR\_EMAIL} \
   --role=roles/run.invoker --platform managed

### Invoke the services

1. Switch back to the second Cloud Shell terminal window or tab.
2. Wait a few seconds, and then invoke the first Cloud Run *billing service* with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 700}'

It takes a few seconds for the updated permissions to propagate, after which this invocation should be successful.

1. Switch to the third Cloud Shell terminal window.
2. Try to invoke the second Cloud Run service with an identity token generated from the same service account:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `1ed9b4d25c9ca6f5` | Provenance: `extracted_page`

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_2\_URL -d '{"userid": "1234", "minBalance": 500}'
   You should now receive a permissions error indicating that the service account has only the minimum set of permissions required to invoke the first service.

Click **Check my progress** to verify your performed task.

Use least privilege to invoke a Cloud Run service

## Congratulations!

In this lab, you have seen how to reconfigure a deployed service to secure access to it, and implemented the principle of least privilege when granting permissions to access resources on Google Cloud. You:

- Deployed a service to Cloud Run.
- Used the gcloud CLI to update the service to require authentication.
- Created a service account with the required permissions to invoke the service.
- Set the minimum permissions required to invoke a specific service on Cloud Run, implementing least privilege.

Follow the [Serverless Expeditions video series](https://www.youtube.com/playlist?list=PLIivdWyY5sqJwq_pgOxcHzusWjXDVCEiX) to learn more about how to use these products within your project.

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/559/labs/564957
ID: `f1958bb938f3cd73` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 11, 2026**
**Lab Last Tested November 11, 2026**

Previous

Next

