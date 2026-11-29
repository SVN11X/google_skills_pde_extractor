# Knowledge Catalog: Qwik Start - Console

- Module: Build a Data Mesh with Knowledge Catalog (`course_templates_681`)
- Submodule: `lab_629080` (kind: `lab`, order: 1)
- Chunks: 7 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/681/labs/629080

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `881178563e4f6e2d` | Provenance: `extracted_page`

# GSP1143

Origen: https://www.skills.google/paths/16/course_templates/681/labs/629080

#### Checkpoints

Create a lake

Check my progress

/ 20

Add zone to your lake

Check my progress

/ 20

Attach an asset to a zone

Check my progress

/ 40

Delete assets, zones, and lakes

Check my progress

/ 20

Create a lake

Check my progress

/ 20

Add zone to your lake

Check my progress

/ 20

Attach an asset to a zone

Check my progress

/ 40

Delete assets, zones, and lakes

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1143

## Overview

[Knowledge Catalog](https://cloud.google.com/dataplex) is an intelligent data fabric that enables organizations to centrally discover, manage, monitor, and govern their data across data lakes, data warehouses, and data marts to power analytics at scale. Specifically, you can use Knowledge Catalog to build a data mesh architecture, which is an organizational and technical approach that decentralizes data ownership among domain data owners.

Knowledge Catalog manages data in a way that doesn’t require data movement or duplication. As you add new data assets, Knowledge Catalog harvests the metadata for both structured and unstructured data, and automatically registers all metadata in a secure, unified metastore. Data and metadata can then be assessed via Google Cloud services such as BigQuery.

In this lab, you learn how to start building your own data mesh by creating and removing lakes, zones, and assets in Knowledge Catalog using the Google Cloud console.

### What you'll do

In this lab, you learn how to perform the following tasks:

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `6cf8560a9b3c78ac` | Provenance: `extracted_page`

- Enable the Cloud Dataplex API.
- Create a lake.
- Add a zone to your lake.
- Attach and detach assets.
- Delete zones and lakes.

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

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `5e2a8fc8dd1ef139` | Provenance: `extracted_page`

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

### Enable the Cloud Dataplex API

Dataplex Universal Catalog is now called Knowledge Catalog. The API, client library, CLI, and IAM names remain unchanged. To learn more, review the documentation page titled [Cloud Dataplex API](https://docs.cloud.google.com/dataplex/docs/reference/rest).

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `c64b4a111a8ebd40` | Provenance: `extracted_page`

1. In the Google Cloud Console, enter **Cloud Dataplex API** in the top search bar.
2. Click on the result for **Cloud Dataplex API** under Marketplace.
3. Click **Enable** (if it is not already enabled).

## Task 1. Create a lake

In Knowledge Catalog, a lake is the highest organizational domain that represents a specific data area or business unit. For example, you can create a lake for each department or data domain in your organization, so that you can organize and provide data for specific user groups.

In this task, you create a lake to start building a data mesh.

1. In the Google Cloud Console, select **Navigation menu** () > **View all products**. Under **Analytics**, select **Knowledge Catalog**.

If prompted **Welcome to the new Knowledge Catalog experience**, click **Close**.

2. Under **Manage lakes**, click **Manage**.
3. Click **+Create lake**.
4. Enter the required information to create a new lake:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | **sensors** |
| **ID** | Leave the default value. |
| **Region** |  |

Leave the other default values.

5. Click **Create**.

It can take up to 3 minutes for the lake to be created.

Click *Check my progress* to verify the objective.
Create a data lake **sensors**

## Task 2. Add a zone to your lake

After you create a lake, you can add zones to the lake. Zones are subdomains within a lake that you can use to categorize data further. For example, you can categorize data by stage, usage, or restrictions.

There are two types of zones:

- Raw zones contain data in raw formats (such as files in Cloud Storage buckets) and are not subject to strict type-checking.
- Curated zones contain data that is cleaned, formatted, and ready for analytics such as BigQuery tables.

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `a4b055dc1c93e40e` | Provenance: `extracted_page`

In this task, you create a raw zone for working with files in a Cloud Storage bucket.

1. On the **Manage** tab, click on the name of your lake.
2. Click **+Add zone**.
3. Enter the required information to create a new zone:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | `temperature raw data` |
| **ID** | Leave the default value. |
| **Type** | **Raw zone** |
| **Data locations** | **Regional** |
| **Discovery settings** | Check **Enable metadata discovery** |

Leave the other default values.

4. Click **Create**.

It can take up to 2 minutes for the zone to be created.

You can perform the next task once the status of the zone is **Active**.

Click *Check my progress* to verify the objective.
Add a zone **temperature raw data** to the lake sensors

## Task 3. Attach an asset to a zone

Data stored in Cloud Storage buckets or BigQuery datasets can be attached as assets to zones within a Knowledge Catalog lake.

In this task, you attach a pre-created Cloud Storage bucket as an asset to your zone in the Google Cloud console.

1. In the Google Cloud console, on the **Zones** tab, click on the name of your zone.
2. On the **Assets** tab, click **+ADD ASSET**.
3. Click **+ADD AN ASSET**.
4. Enter the required information to attach a new asset:

| **Property** | **Value** |
| --- | --- |
| **Type** | **Storage bucket** |
| **Display Name** | `measurements` |
| **ID** | Leave the default value. |

Leave the other default values.

5. For **Bucket**, click **Browse**.
6. Select the bucket named , and then click **Select**.
7. Click **Continue**.
8. For **Discovery settings**, select **Inherit** to inherit the Discovery settings from the zone level, and then click **Continue**.
9. Click **Submit**.

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `de2755c8ccdde315` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Attach an asset **measurements** to the zone **temperature raw data**

## Task 4. Delete assets, zones, and lakes

To delete a lake, you must first detach assets and then delete the zones.

In this task, you detach the asset from the zone, then delete the zone, and last, delete the lake.

### Detach an asset

1. On the left menu, click the **Manage** tab, and then click the name of your lake.
2. On the **Zones** tab, click on the name of your zone.
3. On the **Assets** tab, enable the checkbox to the left of the asset name.
4. Click **Delete assets**.
5. Click **Delete** to confirm.

This action does not delete the underlying data in the Cloud Storage bucket. It simply removes the Cloud Storage bucket from being accessible or discoverable using the lake in Knowledge Catalog.

### Delete a zone

1. On the left menu, click on **Manage** tab, and then click on the name of your lake.
2. On the **Zones** tab, enable the checkbox to the left of the zone name.
3. Click **Delete zone**.
4. Click **Delete** to confirm.

### Delete the lake

1. On the left menu, click on **Manage** tab, and then click on the name of your lake.
2. At the top of the page, click **Delete**.
3. Confirm deletion by typing **delete** into the text box.
4. Click **Delete lake** to confirm.

Click *Check my progress* to verify the objective.
Delete lake **sensors** and nested resources

## Congratulations!

You used the Google Cloud console to create and delete lakes, zones, and assets in Knowledge Catalog.

### Google Cloud training and certification

## [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `f22e9ae321f9cdb8` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated September 29, 2026**

**Lab Last Tested September 29, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

