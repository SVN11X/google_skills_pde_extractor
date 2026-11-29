# Implementing Security in Knowledge Catalog

- Module: Build a Data Mesh with Knowledge Catalog (`course_templates_681`)
- Submodule: `lab_629082` (kind: `lab`, order: 3)
- Chunks: 10 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/681/labs/629082

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `cf6368ee1167c972` | Provenance: `extracted_page`

# GSP1157

Origen: https://www.skills.google/paths/16/course_templates/681/labs/629082

#### Checkpoints

Create a lake, zone, and asset in Knowledge Catalog

Check my progress

/ 25

Grant Dataplex Data Reader role on a Knowledge Catalog asset to another user

Check my progress

/ 25

Grant Dataplex Data Writer role on a Knowledge Catalog asset to another user

Check my progress

/ 25

Upload file to Cloud Storage bucket as a Dataplex Data Writer

Check my progress

/ 25

Create a lake, zone, and asset in Knowledge Catalog

Check my progress

/ 25

Grant Dataplex Data Reader role on a Knowledge Catalog asset to another user

Check my progress

/ 25

Grant Dataplex Data Writer role on a Knowledge Catalog asset to another user

Check my progress

/ 25

Upload file to Cloud Storage bucket as a Dataplex Data Writer

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1157

## Overview

[Knowledge Catalog](https://cloud.google.com/dataplex) is an intelligent data fabric that enables organizations to centrally discover, manage, monitor, and govern their data across data lakes, data warehouses, and data marts to power analytics at scale.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `0b03bfd6324d5ee8` | Provenance: `extracted_page`

Knowledge Catalog provides a flexible [security model](https://cloud.google.com/dataplex/docs/lake-security) that allows you to manage who can access and perform actions on Knowledge Catalog resources. Specifically, Knowledge Catalog security is implemented using different Knowledge Catalog IAM roles that allow users to administer Knowledge Catalog lakes, access data in the lake through the attached assets such as a Cloud Storage bucket or BigQuery dataset, or access metadata about the data connected to a lake.

In this lab, you learn how to implement security in Knowledge Catalog by logging in to a Google Cloud project as a Knowledge Catalog administrator, creating new Knowledge Catalog resources, and assigning and testing Knowledge Catalog IAM roles to other users. You conclude the lab by successfully uploading a new file to a Cloud Storage bucket as a user that has been granted the appropriate IAM role to modify that specific Knowledge Catalog asset.

### What you'll do

- Create a lake, zone, and asset in Knowledge Catalog
- Assign Knowledge Catalog IAM roles to other users
- Test access to a Knowledge Catalog asset as different users with differing Knowledge Catalog IAM roles
- Upload a new file to a Cloud Storage bucket managed as a Knowledge Catalog asset

## Setup and requirements

After you start the lab, **log in to the Google Cloud console as User 1 ()** to begin the first task.

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `cf60caa8ae67d227` | Provenance: `extracted_page`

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

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `89ac5a2da0db6fa1` | Provenance: `extracted_page`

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

### Enable Dataplex API

1. In the Google Cloud Console, enter **Cloud Dataplex API** in the top search bar.
2. Click on the result for **Cloud Dataplex API** under Marketplace.
3. Click **Enable** if it isn't already enabled.

## Task 1. Create a lake, zone, and asset in Knowledge Catalog

To apply and test user access to Knowledge Catalog resources, you first need to create some Knowledge Catalog resources.

In this task, you use the Google Cloud console to create a new Knowledge Catalog lake to store customer information, add a raw zone to the lake, and then attach a pre-created Cloud Storage bucket as a new asset in the zone.

To complete this task, **be sure you are logged in as User 1 ()**, who is a Knowledge Catalog Administrator and can create new Knowledge Catalog resources in the project.

### Create a lake

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `d6b61eec15d149da` | Provenance: `extracted_page`

1. In the Google Cloud Console, in the **Navigation menu** () > **View All Products**, navigate to **Analytics** > **Knowledge Catalog**.

If prompted `Welcome to the new Knowledge Catalog experience`, click **Close**.

2. Under **Manage lakes**, click **Manage**.
3. Click **Create lake**.
4. Enter the required information to create a new lake:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | `Customer Info Lake` |
| **ID** | Leave the default value. |
| **Region** |  |

Leave the other default values.

5. Click **Create**.

It can take up to 3 minutes for the lake to be created.

### Add a zone to the lake

1. On the **Manage** tab, click on the name of your lake.
2. Click **Add zone**.
3. Enter the required information to create a new zone:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | `Customer Raw Zone` |
| **ID** | Leave the default value. |
| **Type** | **Raw zone** |
| **Data locations** | **Regional** |
| **Discovery settings** | Check **Enable metadata discovery** |

Leave the other default values.

4. Click **Create**.

It can take up to 2 minutes for the zone to be created.

You can perform the next task once the status of the zone is **Active**.

### Attach an asset to a zone

1. On the **Zones** tab, click on the name of your zone.
2. On the **Assets** tab, click **Add assets**.
3. Click **Add an asset**.
4. Enter the required information to attach a new asset:

| **Property** | **Value** |
| --- | --- |
| **Type** | **Storage bucket** |
| **Display Name** | `Customer Online Sessions` |
| **ID** | Leave the default value. |
| **Bucket name** | -bucket |

Leave the other default values.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `045101d953c6b815` | Provenance: `extracted_page`

While the Cloud Storage bucket does not contain any files, you can attach it to the zone now, and newly added files will automatically be integrated into the zone.

5. Click **Done**.
6. Click **Continue**.
7. For **Discovery settings**, select **Inherit** to inherit the Discovery settings from the zone level, and then click **Continue**.
8. Click **Submit**.

Click *Check my progress* to verify the objective.
Create a lake, zone, and asset in Knowledge Catalog

## Task 2. Assign Knowledge Catalog Data Reader role to another user

Following the Google recommendation of least privilege, Knowledge Catalog allows Knowledge Catalog administrators to grant Knowledge Catalog IAM roles to users at the level of the project, lake, zone, and individual assets like a Cloud Storage bucket.

In this task, you use the Google Cloud console to assign the Knowledge Catalog Data Reader role to another user, so that they can have read access to the Cloud Storage bucket that is managed as a Knowledge Catalog resource.

To complete this task, **remain logged in as User 1 ()**, who has the appropriate grant Knowledge Catalog IAM roles to other users.

1. In the Google Cloud Console, in the **Navigation menu** () > **View All Products**, under **Analytics**, navigate to **Knowledge Catalog** > **Secure**.
2. In the **Knowledge Catalog** menu, expand the arrow next to the project ID ().
3. Expand the arrow next to the name of your lake.
4. Expand the arrow next to the name of your zone.
5. Click on the asset name (Customer Online Sessions).
6. Click **Grant access**.
7. For **New principals**, enter the email for User 2:
8. For **Select a role**, select **Dataplex Data Reader** under **Cloud Dataplex**.
9. Click **Save**.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `4e07644ecc209fad` | Provenance: `extracted_page`

To see the updated data permissions, refresh the page. It can take a few minutes for the permissions to be applied.

Click *Check my progress* to verify the objective.
Assign Knowledge Catalog Data Reader role to another user

### Log out of the project as User 1

Log out of the project as User 1. In the next task, you log in to the project as User 2.

1. Click on the profile icon on the top right of the Google Cloud console.
2. Click **Sign out**.

If asked to confirm, click **Leave**.

## Task 3. Test access to Knowledge Catalog resources as a Knowledge Catalog Data Reader

Users who have been granted only the Knowledge Catalog Data Reader role on an asset have access to view the Knowledge Catalog asset but cannot modify it. For example, users with only the Knowledge Catalog Data Reader role on a Cloud Storage bucket cannot add new files to the bucket that is managed as a Knowledge Catalog asset.

In this task, you use the Google Cloud console to test access for User 2 to Knowledge Catalog resources by attempting to add a new file to the pre-created Cloud Storage bucket.

To complete this task, **log in to the project as User 2 ()**.

1. In the Google Cloud Console, in the **Navigation menu** (), navigate to **Cloud Storage** > **Buckets**.
2. Click on the bucket that has been precreated for you: -bucket
3. Click **Upload** > **Upload files**.
4. Select any file of your choice.

If you need a sample file, you can download the following [test CSV file](https://storage.googleapis.com/spls/gsp1157/test.csv), and use it as the upload file.

5. Click **Open**.

Notice that you receive an error, and no files are uploaded to the bucket.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `4b22e4d6fadad983` | Provenance: `extracted_page`

User 2 is denied access to upload a new file to the Cloud Storage bucket because the user has only been granted read access to the Knowledge Catalog asset.

### Log out of the project as User 2

Log out of the project as User 2. In the next task, you log in to the project as User 1.

1. Click on the profile icon on the top right of the Google Cloud console.
2. Click **Sign out**.

If asked to confirm, click **Leave**.

## Task 4. Assign Knowledge Catalog Writer role to another user

In this task, you use the Google Cloud console to assign the Knowledge Catalog Writer Role on the bucket to User 2, so that they can modify the bucket by adding new files.

To complete this task, **log in to the project as User 1 ()**, who has the appropriate grant Knowledge Catalog IAM roles to other users.

1. In the Google Cloud Console, in the **Navigation menu** () > **View All Products**, under **Analytics**, navigate to **Knowledge Catalog** > **Secure**.
2. In the **Knowledge Catalog** menu, expand the arrow next to the project ID ().
3. Expand the arrow next to the name of your lake.
4. Expand the arrow next to the name of your zone.
5. Click on the asset name (Customer Online Sessions).
6. Click on **Edit principal** (pencil icon) next to the email for User 2:
7. For **Role**, select **Dataplex Data Writer** under **Cloud Dataplex**.
8. Click **Save**.

To see the updated data permissions, refresh the page. It can take a few minutes for the permissions to be applied.

Click *Check my progress* to verify the objective.
Assign Knowledge Catalog Data Writer role to another user

### Log out of the project as User 1

Log out of the project as User 1. In the next task, you log in to the project as User 2.

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `14a675a654094dfd` | Provenance: `extracted_page`

1. Click on the profile icon on the top right of the Google Cloud console.
2. Click **Sign out**.

If asked to confirm, click **Leave**.

## Task 5. Upload new file to Cloud Storage bucket as a Knowledge Catalog Data Writer

Users who have been granted the Knowledge Catalog Data Writer role on an asset have access to modify the asset, including the ability to add new files to a Cloud Storage bucket that is managed as a Knowledge Catalog asset.

In this task, you use the Google Cloud console to test access again for User 2 to Knowledge Catalog resources by successfully adding a new file to the pre-created Cloud Storage bucket.

To complete this task, **log in to the project as User 2 ()**.

1. In the Google Cloud Console, in the **Navigation menu** (), navigate to **Cloud Storage** > **Buckets**.
2. Click on the bucket that has been precreated for you: -bucket
3. Click **Upload** > **Upload files**.
4. Select any file of your choice.

If you need a sample file, you can download the following [test CSV file](https://storage.googleapis.com/spls/gsp1157/test.csv), and use it as the upload file.

5. Click **Open**.

User 2 can successfully upload a new file to the Cloud Storage bucket as a Knowledge Catalog Data Writer.

Click *Check my progress* to verify the objective.
Upload a file to the Cloud Storage bucket as a Knowledge Catalog Data Writer

## Congratulations!

You implemented security in Knowledge Catalog by assigning and testing the appropriate Knowledge Catalog IAM role to another user, so that the user can successfully modify the files in a Cloud Storage bucket that is managed as a Knowledge Catalog asset.

### Google Cloud training and certification

## [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `45ccc9d5cab68283` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated June 24, 2026**

**Lab Last Tested June 24, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

