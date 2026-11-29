# Building Batch Pipelines in Cloud Data Fusion

- Module: Build Batch Data Pipelines on Google Cloud (`course_templates_53`)
- Submodule: `lab_592818` (kind: `lab`, order: 28)
- Chunks: 13 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/53/labs/592818

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `3db08306eee1e24d` | Provenance: `extracted_page`

# GSP807

Origen: https://www.skills.google/paths/16/course_templates/53/labs/592818

#### Checkpoints

Load the data

Check my progress

/ 25

Add Cloud Data Fusion API Service Agent role to service account

Check my progress

/ 25

Deploy and execute batch pipeline

Check my progress

/ 25

View the results

Check my progress

/ 25

Load the data

Check my progress

/ 25

Add Cloud Data Fusion API Service Agent role to service account

Check my progress

/ 25

Deploy and execute batch pipeline

Check my progress

/ 25

View the results

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP807

## Overview

ETL stands for Extract Transform and Load. There are various other mutations of this concept
including EL, ELT, and ELTL.

This lab will teach you how to use the Pipeline Studio in Cloud Data Fusion to build an ETL pipeline. Pipeline Studio exposes the building blocks and built-in plugins for you to build your batch pipeline, one node at a time. You will also use the Wrangler plugin to build and apply transformations to your data that goes through the pipeline.

The most common source of data for ETL applications is typically data stored in comma separated value (CSV) format text files, as many database systems export and import data in this fashion. For the purposes of this lab you’ll be using a CSV file, but the same techniques can be applied to DB sources as well as any other data source that you have available.

The output will be written to a BigQuery table and you’ll use standard SQL to perform data analytics against this target data set.

### Objectives

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `0606896e1b1ade0c` | Provenance: `extracted_page`

In this lab, you will learn how to:

- Create a batch pipeline with Pipeline Studio in Cloud Data Fusion.
- Use Wrangler to interactively transform data.
- Write output into BigQuery.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, 02:00:00), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.

**Note:** Once you click **Start lab**, it will take about **15 - 20 minutes** for the lab to provision necessary resources and create a Data Fusion instance.
   During that time, you can read through the steps below to get familiar with the goals of the lab.When you see lab credentials (**Username** and **Password**) in the left panel, the instance is created and you can continue logging into the console.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud console.
5. Click **Open Google console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### How to start your lab and sign in to the Google Cloud console

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `367c2c456bf43296` | Provenance: `extracted_page`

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

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `42a880e63e3651ed` | Provenance: `extracted_page`

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Check project permissions

Before you begin working on Google Cloud, you must ensure that your project has the correct permissions within Identity and Access Management (IAM).

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `3ab8e44eeb1131ca` | Provenance: `extracted_page`

1. In the Google Cloud console, on the **Navigation menu** (), click **IAM & Admin** > **IAM**.
2. Confirm that the default compute Service Account `{project-number}-compute@developer.gserviceaccount.com` is present and has the `editor` role assigned. The account prefix is the project number, which you can find on **Navigation menu** > **Cloud overview**.

If the account is not present in IAM or does not have the `editor` role, follow the steps below to assign the required role.

1. In the Google Cloud console, on the **Navigation menu**, click **Cloud overview**.
2. From the **Project info** card, copy the **Project number**.
3. On the **Navigation menu**, click **IAM & Admin** > **IAM**.
4. At the top of the **IAM** page, click **Add**.
5. For **New principals**, type:

{project-number}-compute@developer.gserviceaccount.com

Replace `{project-number}` with your project number.

6. For **Select a role**, select **Basic** (or Project) > **Editor**.
7. Click **Save**.

## Task 1. Load the data

In this task, you create a Cloud Storage bucket in your project and stage a CSV file. Cloud Data Fusion later reads data out of this storage bucket.

1. In Cloud Shell, execute the following commands to create a new bucket and copy the relevant data into it:

export BUCKET=$GOOGLE\_CLOUD\_PROJECT
gcloud storage buckets create gs://$BUCKET

The created bucket name is your Project ID.

2. To copy the data files (a CSV and an XML file) into your bucket, run the following command:

gsutil cp gs://cloud-training/OCBL163/titanic.csv gs://$BUCKET

Click *Check my progress* to verify the objective.
Load the data

## Task 2. Add the necessary permissions for your Cloud Data Fusion instance

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `97203ea92e29ffec` | Provenance: `extracted_page`

In this task, you grant the necessary IAM roles to the service account associated with the Cloud Data Fusion instance.

1. In the Google Cloud console, on the **Navigation menu** click **View All Products**, from **Analytics** Categories, select **Data Fusion > Instances**. You should see a Cloud Data Fusion instance already setup and ready for use.

**Note**: Creation of the instance takes around 10 minutes. Please wait for it to be ready.

2. In the Google Cloud console, on the Navigation menu, click **IAM & Admin > IAM**.
3. Locate the Compute Engine default service account `{project-number}-compute@developer.gserviceaccount.com`, and then copy the **Service Account** to your clipboard.
4. On the IAM Permissions page, click **+Grant Access**.
5. In the New principals field paste the service account.
6. For **Select a role**, type **Cloud Data Fusion API Service Agent**, then select it.
7. Click **+ Add another role**.
8. For **Select a role**, type **Dataproc Administrator**, then select it.
9. Click **Save**.

Click *Check my progress* to verify the objective.
Add Cloud Data Fusion API Service Agent role to service account

### Grant service account user permission

1. In the console, on the **Navigation menu**, click **IAM & admin > IAM**.
2. Select the **Include Google-provided role grants** checkbox.
3. Scroll down the list to find the Google-managed Cloud Data Fusion service account that looks like `service-{project-number}@gcp-sa-datafusion.iam.gserviceaccount.com` and then copy the service account name to your clipboard.

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `d0927cabd7174e7b` | Provenance: `extracted_page`

4. Next, navigate to the **IAM & admin > Service Accounts**.
5. Click on the default compute engine account that looks like `{project-number}-compute@developer.gserviceaccount.com`, and select the **Principals with access** tab on the top navigation.
6. Click on the **Grant Access** button.
7. In the **New Principals** field, paste the service account you copied earlier.
8. In the **Role** dropdown menu, select **Service Account User**.
9. Click **Save**.

## Task 3. Build a batch pipeline

In this task, you use the Wrangler component in Cloud Data Fusion to prepare and clean raw data. This iterative process allows you to visualize transformations in real time.

1. In the Google Cloud console, on the **Navigation menu**, click **Data Fusion > Instances**.
2. For your instance, click **View Instance**. If prompted, use your lab credentials to sign in. If prompted to take a tour, click **No, Thanks**.
3. In the Cloud Data Fusion UI, on the **Navigation menu**, click **Wrangler**.
4. On the left panel, click **(GCS) Google Cloud Storage**, select **Cloud Storage Default**.
5. Click on the bucket corresponding to your project ID.
6. Click on **titanic.csv**.
7. In the **Parsing Options** dialog box, for **Format**, select **text**, and then click **Confirm**.

The data is loaded into the Wrangler screen. You can now start applying the data transformations iteratively.

8. To parse the raw CSV data into a tabular format, click the **arrow** next to the **body** column heading, select **Parse**, and then select **CSV**.
9. In the **Parse as CSV dialog** box, select the **Set first row as header** checkbox, and then click **Apply**.

**Note:** You may ignore the **deprecation** warning next to the **Set first row as header** checkbox.

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `8631cfd992d68276` | Provenance: `extracted_page`

10. At this stage, the raw data is parsed and you can see the columns generated by this operation (columns to the right of the *body* column). On the far right, you see the list of all column names.

11. To remove the raw data column, click the **arrow** next to the **body** column heading, and then click **Delete column**.

**Note:** To apply transformations, you can also use the command line interface (CLI). The CLI is the black bar at the bottom of the screen (with the green **$** prompt). As you start typing commands the autofill feature kicks in and presents you with a matching option. For example, to drop the body column, you could have alternatively used the directive: `drop :body`.

12. On the right side of the Wrangler UI, click the **Transformation steps** tab to view your current recipe.

**Note:** Both the menu selections and the CLI create directives that are visible on the **Transformation steps**
tab on the right of the screen. Directives are individual transformations that are collectively referred to as a recipe.

For the purpose of this lab, the two transformations, or recipe, are sufficient to create the ETL pipeline. The next step is to bring this recipe into a pipeline building step where the recipe represents the T in ETL.

13. Click on the **Create a Pipeline** button to jump into the next section to create a pipeline, where you’ll see how the ETL pipeline comes together.
14. When presented with the next dialog, select **Batch pipeline** to continue.

**Note:** A batch pipeline can be run interactively or scheduled to run as frequently as every 5 minutes or as little as once a year.

## Task 4. Configure the BigQuery sink

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `d10abe6f9202781d` | Provenance: `extracted_page`

The rest of the pipeline building tasks will take in the pipeline studio, the UI that lets you compose data pipelines visually. You should now see the primary building blocks of your ETL pipeline in the studio.

At this point, you will see two nodes in your pipeline: the **GCS File** plugin that will read the CSV file from Google Cloud Storage and the **Wrangler** plugin that contains the recipe with the transformations.

**Note:** A node in a pipeline is an object that is connected in a sequence to produce a Directed Acyclic Graph. E.g. Source, Sink, Transform, Action, etc.

These two plugins (nodes) represent the E and the T in your ETL pipeline. To complete this pipeline add the BigQuery sink, the L portion of our ETL.

1. To add the BigQuery sink to the pipeline, navigate to the **Sink** section on the left panel and click on the **BigQuery** icon to place it on the canvas.

2. Once the BigQuery sink has been placed on the canvas, connect the Wrangler node with the BigQuery node. Do this by dragging the arrow from the Wrangler node to connect to the BigQuery node as illustrated below. All that’s left to do now is to specify some configuration options so that you can write the data to the dataset you want.

## Task 5. Configure the pipeline

Now it’s time to configure the pipeline. You can do this by opening each of the nodes' properties to verify its settings and/or make any additional changes.

1. Hover your mouse over the **GCS** node and a **Properties** button will be displayed. Click on this button to open up the configuration settings.

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `093cdf1ab7e96134` | Provenance: `extracted_page`

Each plugin has a few mandatory fields that must be present and they are marked with an asterisk ( \* ). Depending on the plugin you are using, you may see an **Input** **Schema**, on the left, a **Configuration** section in the middle, and an **Output** **Schema** on the right.

You will notice that Sink plugins don’t have an output schema and Source plugins don’t have an input schema. Both Sink and Source plugins will have a mandatory **Reference Name** field as well to identify the data source/sink for lineage.

Each plugin will have a **Label** field. This is the label of the node you see on the canvas where your pipeline is displayed.

2. Click the **X** on the top right of the Properties box to close it.
3. Next, hover over your **Wrangler** node and click on **Properties**.

**Note:** 
Plugins like Wrangler that contain an input schema. These are the fields that are being passed in to the plugin to be processed. Once they are processed by the plugin outgoing data may be sent out in the output schema to the next node in the pipeline, or in the case of a sink written to a dataset.

4. Click on **X** on the top right of the Properties box to close it.
5. Hover your mouse over your BigQuery node, click on **Properties** and enter the following configuration settings:

- For **Reference Name**, enter `Titanic_BQ`.
   - For **Dataset**, enter `demo`.
   - For **Table**, enter `titanic`.
6. Click on **X** on the top right of the Properties box to close it.

## Task 6. Test the pipeline

All that’s left to do now is to test your pipeline to see that it works as expected, but before you do that make sure to name and save your draft so you won’t lose any of your work.

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `0bb282925b977134` | Provenance: `extracted_page`

1. Now click **Save** from the upper-right corner menu. You will be prompted to give a **Name** and add a **description** to the pipeline.

- Enter `ETL-batch-pipeline` as the name of your **pipeline**.
   - Enter `ETL pipeline to parse CSV, transform and write output to BigQuery` for the **description**.
2. Click on **Save**.
3. To test your pipeline, click on the **Preview** icon. The button bar will now show a run icon that you can click to run the pipeline in preview mode.
4. Click on the **Run** icon. While the pipeline is running in preview mode, no data is actually written to the BigQuery table, but you will be able to confirm that data is being read properly and that it will be written as expected once the pipeline is deployed. The preview button is a toggle so be sure to click it again to get out of preview mode when done.
5. When your pipeline completes running, hover your mouse over your **Wrangler** node and click on **Properties**.Then click on **Preview** tab. If all went well you should see the raw data that came in from the input, the node to the left, and the parsed records that will be emitted as output, to the node on the right.Click on **X** on the top right of the Properties box to close it.

**Note:** Each node that operates on data should show you similar output. This is a good way to prove your work to make sure you are on the right track before deploying your pipeline. If you encounter any errors you can easily fix it while in draft mode.

6. Click on the **Preview** icon again, this time to toggle out of Preview mode.
7. If everything looks good so far, you can proceed to deploy the pipeline. Click on the **Deploy** icon on the top right to deploy the pipeline.

You will see a confirmation dialog that your pipeline is being deployed:

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `796077e1fce51b50` | Provenance: `extracted_page`

8. Once your pipeline has successfully deployed, you’re now ready to run your ETL pipeline and load some data into BigQuery.
9. Click on the **Run** icon to execute the ETL job.
10. When done, you should see pipeline status changes to **Succeeded** indicating that the pipeline ran successfully.
11. As data is processed by the pipeline, you will see metrics being emitted by each node in the pipeline indicating how many records have been processed.
    In the parse operation it displays 892 records whereas in the source there were 893 records, so what happened? The parse operation took the first row and consumed it to set the column headings, so the remaining 892 records are what was left to process.

Click *Check my progress* to verify the objective
Deploy and execute batch pipeline

## Task 7. View the results

The pipeline writes output into a BigQuery table. You can verify that using the following steps.

1. In a new tab, open the [BigQuery UI in the Cloud Console](https://console.cloud.google.com/bigquery) or right-click on the Console tab and select **Duplicate**, then use the **Navigation menu** to select **BigQuery**. When prompted, click **Done**.
2. In the left pane, in the **Classic Explorer** section, click your `Project ID` (it will start with `qwiklabs`).
3. Under the **demo** dataset in your project, click the **titanic** table and click **"+"** (SQL query), then run a simple query, such as:

SELECT \* FROM `demo.titanic` LIMIT 10

Click *Check my progress* to verify the objective
View the results

## Congratulations!

You have now learned to use the building blocks available in Cloud Data Fusion's *Pipeline Studio* to build a batch pipeline. You also learned to use Wrangler to create transformation steps for your data.

### Take your next lab

## [page] GSP807
Source: https://www.skills.google/paths/16/course_templates/53/labs/592818
ID: `aee4e89f8938f00d` | Provenance: `extracted_page`

Continue with [Building Transformations and Preparing Data with Wrangler in Cloud Data Fusion](https://skills.google/catalog_lab/2725).

**Manual Last Updated September 3, 2026**

**Lab Last Tested September 3, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

