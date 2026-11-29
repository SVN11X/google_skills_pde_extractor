# Use Apache Beam and Bigtable to Enrich esports DLC Data

- Module: Build Streaming Data Pipelines on Google Cloud (`course_templates_52`)
- Submodule: `lab_592753` (kind: `lab`, order: 8)
- Chunks: 9 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/52/labs/592753

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `20b9f72e1b1220b9` | Provenance: `extracted_page`

# GSP1345

Origen: https://www.skills.google/paths/16/course_templates/52/labs/592753

#### Checkpoints

Create the Google Cloud resources

Check my progress

/ 20

Install packages and set environment variables

Check my progress

/ 20

Train the model

Check my progress

/ 20

Configure the Bigtable table and publish messages to Pub/Sub

Check my progress

/ 20

Use the BigTable enrichment handler and transform

Check my progress

/ 10

Run inference and the pipeline

Check my progress

/ 10

Create the Google Cloud resources

Check my progress

/ 20

Install packages and set environment variables

Check my progress

/ 20

Train the model

Check my progress

/ 20

Configure the Bigtable table and publish messages to Pub/Sub

Check my progress

/ 20

Use the BigTable enrichment handler and transform

Check my progress

/ 10

Run inference and the pipeline

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1345

## Overview

Imagine you are a data engineer for Cymbal Gaming. You and the development
team are building a new esports game, "Galactic Grand Prix." The game produces
real-time data based on heads-up games between two players from different
teams. For example, two players compete in an event, a winner is determined, and
points are awarded to the winning player and team. You are tasked with creating
recommendations for DLC purchase data. If a player purchases DLC for their
character in Galactic Grand Prix, you offer them other items based on what other
competitors purchase.

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `b43011ad6edab397` | Provenance: `extracted_page`

You have read about Pub/Sub and know how to use it with streaming data in Google
Cloud. You have also read about Dataflow (Google Cloud's managed Apache Beam
service) and Bigtable, a NoSQL database on Google Cloud. You suspect that you
can use these services with a Jupyter notebook to build a solution to offer
other DLC items to customers based on purchases, but you are not sure where to
start.

The following table lists the tasks that you perform in this lab:

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `6110363cddc65569` | Provenance: `extracted_page`

| Numbered Task | Detail |
| --- | --- |
| 1. | **Create Google Cloud resources:** In this task, you create the Pub/Sub topic, subscription, and Bigtable instance. You create the table later in the notebook. |
| 2. | **Open the notebook in Agent Platform Workbench and choose a kernel:** In this task, you open the notebook in Agent Platform Workbench and select the Python 3 kernel. |
| 3. | **Install packages and configure the notebook for your project:**   You use various Python libraries in this lab, including PyTorch (as the model for tensors) and Apache Beam (to support Dataflow integration). These libraries install after your lab is provisioned, and you reference them in the Jupyter notebook throughout the lab. You also configure the notebook to access resources in your project, such as the Cloud Storage bucket provided to you at lab launch. |
| 4. | **Train the model:**   In this task, you train the [PyTorch model](https://cloud.google.com/vertex-ai/docs/start/pytorch) with Galactic Grand Prix player purchase data for DLC products, as tensors. |
| 5. | **Configure the Bigtable table and publish messages to Pub/Sub:**   In this task, you configure the Bigtable table in your instance and publish messages to your Pub/Sub subscription. |
| 6. | **Use the Bigtable enrichment handler and transform:**   In this task, you use the Bigtable enrichment handler and transform. |
| 7. | **Run inference and the pipeline:**   In this task, you use the `PyTorchModelHandlerTensor` interface to run inference, and then run the pipeline. |

## Objectives

In this lab, you learn how to perform the following tasks:

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `7a460b346ad581f9` | Provenance: `extracted_page`

- Train a PyTorch model with purchase data, represented as tensors.
- Enrich new purchases from Pub/Sub with demographic data.
- Recommend products to new customers using a Dataflow pipeline.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `dadc3b2c9ce28828` | Provenance: `extracted_page`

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

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Create the Google Cloud resources

In this task, you create the Google Cloud resources that support the lab,
including the Pub/Sub topic, subscription, and Bigtable instance. You use
Cloud Shell commands to create these resources to expedite the process.

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `a10d4ca93c7e6b01` | Provenance: `extracted_page`

To use gcloud CLI commands effectively, first access Google Cloud Shell and set
environment variables.

### Access Cloud Shell and set environment variables

1. To open Cloud Shell, click **Activate Cloud Shell**.
2. In the pop-up window, click **Continue**, and then click **Authorize** to
   authorize Cloud Shell.
3. Run the following command:

export PROJECT\_ID="{{{project\_0.project\_id|set at lab start}}}"
4. Run the following command to confirm that the variable is stored:

echo ${PROJECT\_ID}

You use this variable later in the lab.

### Create the Bigtable instance

1. Run the following command to create the Bigtable instance:

gcloud bigtable instances create instance \
   --display-name="My Bigtable Instance" \
   --cluster-config=id=my-cluster,zone={{{project\_0.default\_zone | Zone}}},nodes=1

A confirmation message indicates that the instance was created.

**Note:** You create the Bigtable table later in your Jupyter notebook.

### Create the Pub/Sub topic and subscription

1. Run the following command to create the Pub/Sub topic:

gcloud pubsub topics create customer-data

A confirmation message indicates that the Pub/Sub topic was created.

2. Run the following command to create the Pub/Sub subscription for your topic:

gcloud pubsub subscriptions create customer-data\_sub --topic=customer-data

A confirmation message indicates that the subscription was added to the topic.

Click **Check my progress** to verify the objective.
Create the Google Cloud resources.

## Task 2. Open the notebook in Agent Platform Workbench and choose kernel

### Task 2a. Open the notebook

1. In the Google Cloud console, on the Navigation menu (), click **Agent Platform > Notebooks > Workbench**.
2. Find the  instance and click on the **Open JupyterLab** button.

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `8efdd828fd4ab592` | Provenance: `extracted_page`

The JupyterLab interface for your Workbench instance opens in a new browser tab.

### Task 2b. Choose the kernel

1. Open the  file.
2. In the Select Kernel dialog, choose **Python 3 (Local)** from the list of
   available kernels.

## Task 3. Import Python packages and set environment variables

In this task, you import the necessary Python packages to use this notebook and
set environment variables.

1. In the notebook, complete the steps in the **Install packages, and configure
   the notebook** section.

For **Project ID**, use , for
   **instance\_id**, use `instance`, and for **table\_id**, use `customer_data`.
   Recall that you created the Bigtable instance in Task 1. Setting these
   values now makes sure that you can successfully complete later tasks in this
   notebook. Failure to do so might generate errors.

Click **Check my progress** to verify the objective.
Install packages and configure the notebook.

## Task 4. Train the model

In this task, you create the dataset and convert the data within it to tensors.
You then build the PyTorch model and train it with these tensors.

1. In the notebook, complete the steps in the **Train the model** section.

Click **Check my progress** to verify the objective.
Train the model.

## Task 5. Configure the Bigtable table and publish messages to Pub/Sub

In this task, you create and configure the Bigtable table with the column
families, and then load data to the table. You also publish messages to Pub/Sub.

1. In the notebook, run the cells in the **Configure the Bigtable table and
   publish messages to Pub/Sub** section.

Click **Check my progress** to verify the objective.
Configure the Bigtable table and publish messages to Pub/Sub.

## Task 6. Use the Bigtable enrichment handler and transform

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `dad7bef75cde8fbe` | Provenance: `extracted_page`

In this task, you use the Bigtable enrichment handler, a specialized connector
in your Dataflow pipeline that performs the enrichment process using Bigtable as
the data source. You also use the Bigtable enrichment transform. Think of the
Bigtable enrichment handler as the tool and the transform as the verb that
initiates it in your code.

1. In the notebook, run the cells in the **Use the Bigtable enrichment handler
   and transform** section.

Click **Check my progress** to verify the objective.
Use the Bigtable enrichment handler and transform.

## Task 7. Run inference and the pipeline

In this task, you run inference with the PyTorch model and run the Dataflow
pipeline.

1. In the notebook, run the cells in the **Run inference and the pipeline**
   section.

**Important:** After you get the three recommendations provided by the
pipeline in the last cell, as noted in the notebook, the cell continues
running. You must manually stop it. If you do not stop the cell manually, the
pipeline automatically stops when the lab environment times out.

Click **Check my progress** to verify the objective.
Run inference and the pipeline.

## Congratulations!

In this lab, you learned how to train a PyTorch model with purchase data
represented as tensors. You also learned how to enrich new purchases from
Pub/Sub with demographic data and then recommend new DLC products to customers
with your Dataflow pipeline.

### Google Cloud training and certification

## [page] GSP1345
Source: https://www.skills.google/paths/16/course_templates/52/labs/592753
ID: `28f2b0f5dc299ad6` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated: October 27, 2026**
**Lab Last Tested: October 27, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

