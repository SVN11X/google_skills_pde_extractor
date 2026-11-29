# Create and Add Aspects to Knowledge Catalog Assets

- Module: Build a Data Mesh with Knowledge Catalog (`course_templates_681`)
- Submodule: `lab_629081` (kind: `lab`, order: 2)
- Chunks: 7 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/681/labs/629081

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `36e07d1ef18a4631` | Provenance: `extracted_page`

# GSP1145

Origen: https://www.skills.google/paths/16/course_templates/681/labs/629081

#### Checkpoints

Create a lake, zone, and asset in Knowledge Catalog

Check my progress

/ 30

Create an aspect type

Check my progress

/ 30

Add an aspect to assets

Check my progress

/ 40

Create a lake, zone, and asset in Knowledge Catalog

Check my progress

/ 30

Create an aspect type

Check my progress

/ 30

Add an aspect to assets

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1145

## Overview

[Knowledge Catalog](https://cloud.google.com/dataplex) is an intelligent data fabric that enables organizations to centrally discover, manage, monitor, and govern their data across data lakes, data warehouses, and data marts to power analytics at scale.

Knowledge Catalog is a fully managed, scalable metadata management service within Knowledge Catalog. Knowledge Catalog lets you create aspect types and then add those aspects to data assets. Aspects let you capture metadata within entries. Adding aspects to an entry (or asset) helps provide meaningful context to anyone who needs to use the asset. You can use aspects to store business metadata (for example, data classification) and technical metadata (for example, schema).

Aspects allow you to add custom metadata to assets for easy identification and retrieval, such as adding an aspect to certain assets to identify that they contain protected or sensitive data. You can also create reusable aspect types to rapidly add the same aspects to different data assets.

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `9ced5ddc4464c243` | Provenance: `extracted_page`

In this lab, you learn how to use Knowledge Catalog to create an aspect type, add the aspect to Knowledge Catalog assets, and then use the aspect to search for assets.

### What you'll learn

In this lab, you learn how to perform the following:

- Enable the Dataplex API.
- Create a lake, zone, and asset in Knowledge Catalog.
- Create an aspect type.
- Add an aspect to assets.
- Search for assets using aspects.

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

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `a5d2eb942e905216` | Provenance: `extracted_page`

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

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Enable Dataplex API

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `bbf92de9ad7fd9b2` | Provenance: `extracted_page`

1. In the Google Cloud console title bar, type **Cloud Dataplex API** in the **Search** field and then click **Cloud Dataplex API** in the search results.
2. If needed, click **Enable** to enable the Cloud Dataplex API.

## Task 1. Create a lake, zone, and asset

In this task, you create a new Knowledge Catalog lake to store customer order information, add a curated zone to the lake, and then attach a pre-created BigQuery dataset as a new asset in the zone.

### Create a lake

1. In the **Navigation menu** () click **View all products**. Under **Analytics**, click **Knowledge Catalog**.
2. In the left pane, under **Manage lakes**, click **Manage**.
3. Click **Create Lake**.
4. Set the properties below as follows, leave the remaining properties as their default.

| **Property** | **Value** |
| --- | --- |
| **Display Name** | **Orders Lake** |
| **Region** |  |

5. Scroll down and click **Create**.

It can take a few minutes for the lake to be created.

You can proceed to the next section once the status of the lake is **Active**.

### Add a zone to the lake

1. In the **Lakes** list, click **Orders Lake**.
2. Click **Add zone**.
3. Set the properties below as follows to create a new zone. Leave all other properties at their default values.

| **Property** | **Value** |
| --- | --- |
| **Display Name** | **Customer Curated Zone** |
| **Type** | **Curated zone** |
| **Data locations** | **Regional** |

4. Click **Create**.

It can take a few minutes for the zone to be created.

You can proceed to the next section once the status of the zone is **Active**.

### Attach an asset to a zone

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `2ebac6481e2cbab8` | Provenance: `extracted_page`

1. In the **Zones** instance list, click **Customer Curated Zone**.
2. Click **Add assets**.
3. Click **Add an asset**.
4. Set the properties below as follows, and leave the remaining properties at the default values:

| **Property** | **Value** |
| --- | --- |
| **Type** | **BigQuery dataset** |
| **Display Name** | **Customer Details Dataset** |
| **Dataset** | **.customers** |

5. Click **Continue**.
6. For **Discovery settings**, select **Inherit** to inherit the Discovery settings from the zone level, and then click **Continue**.
7. Click **Submit**.

Create a lake, zone, and asset in Knowledge Catalog

## Task 2. Create an aspect type

An aspect type is a reusable template for aspects. Every aspect is an instance of an aspect type. To add an aspect to an asset, you first need to create one or more aspect types.

In this task, you create an aspect type to label BigQuery table columns with a protected status. With a public aspect type, users with access to the BigQuery table can see the aspects applied to the columns.

1. On the left pane, under **Manage Metadata**, click **Metadata Types**.
2. Select the **Aspect types** tab, then click **Create**.
3. Enter the required information to define the aspect type:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | **Protected Data Aspect** |
| **Location** |  |

4. In the **Template** section, click **Add field** and enter the required information to add a new field to the aspect type:

| **Property** | **Value** |
| --- | --- |
| **Field Display Name** | **Protected Data Flag** |
| **Type** | **Enum** |

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `67323e1d716168e1` | Provenance: `extracted_page`

5. Select the **Is Required** checkbox.
6. Click **Add an enum value**.
7. For **Values**, enter **Yes**.
8. Click **Done**.
9. Click **Add an enum value**.
10. For **Values**, enter **No**.
11. Click **Done**.
12. Click **Save**.

**Note:** It can take a few minutes for the aspect type to be created before the progress check returns a successful message.

Create an aspect type

## Task 3. Add an aspect to assets

After you create an aspect type, you can add that aspect to any number of data assets.

In this task, you add the Protected Data aspect to columns in the BigQuery table that need a protected data status.

### Add an aspect to the entry

1. On the left menu, under **Discover**, click **Search**.
2. In the Search bar, click **Filters** > **Systems**, select the **BigQuery** checkbox, and then click **OK**.
3. Type **customer\_details** in the **Search** box, and then click **customer\_details** from the search results.
4. Scroll down to the **Aspects** section, and then next to **Optional aspects**, click **Add**.
5. In the **Filter** box, type **protected data aspect**, and then click **Protected Data Aspect**.
6. For **Protected Data Flag**, select **Yes**.
7. Click **Save**.

### Add an aspect to a column of the entry

1. Click the **Schema** tab.
2. Select the following column checkboxes:

- zip
   - state
   - last\_name
   - country
   - email
   - latitude
   - first\_name
   - city
   - longitude
3. Click **Add aspect**.
4. Click **Protected Data Aspect**.
5. For **Protected Data Flag**, select **Yes**.
6. Click **Save**.

**Note:** It can take a few minutes for the aspect type to be added to the asset before the progress check returns a successful message.

Add an aspect to assets

## Task 4. Search for assets using aspects

## [page] GSP1145
Source: https://www.skills.google/paths/16/course_templates/681/labs/629081
ID: `72acf9d57035571e` | Provenance: `extracted_page`

After you add an aspect to an asset, such as a table column, you can search for that asset using the aspect name in Knowledge Catalog.

In this task, you search for the assets that have the Protected Data aspect applied.

1. On the left menu, under **Discover**, click **Search**.

Because you selected Knowledge Catalog in an earlier task, the search bar will use it to retrieve the results.

2. In the Search bar, click **Filters** > **Aspect Types**, select the **Protected Data Aspect** checkbox, and then click **OK**.
3. Click the **customer\_details** table.
4. Click the **Schema** tab to see the Protected Data aspects on the specified columns.

## Congratulations!

You used Knowledge Catalog Universal Catalog to create an aspect type, added the aspect to Knowledge Catalog assets, and then used the aspect to search for assets.

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated June 25, 2026**

**Lab Last Tested June 25, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

