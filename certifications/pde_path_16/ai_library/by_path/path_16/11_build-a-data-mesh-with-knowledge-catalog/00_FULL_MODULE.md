# 11. Build a Data Mesh with Knowledge Catalog

- Path: `16` | Module ID: `course_templates_681`
- Submodules: 6 | Total chunks: 42

## Tabla de contenidos

- 00. Build a Data Mesh with Knowledge Catalog (`overview`, 1 chunks)
- 01. Knowledge Catalog: Qwik Start - Console (`lab`, 7 chunks)
- 02. Create and Add Aspects to Knowledge Catalog Assets (`lab`, 7 chunks)
- 03. Implementing Security in Knowledge Catalog (`lab`, 10 chunks)
- 04. Assessing Data Quality with Knowledge Catalog (`lab`, 11 chunks)
- 05. Build a Data Mesh with Knowledge Catalog: Challenge Lab (`lab`, 6 chunks)

## 00. Build a Data Mesh with Knowledge Catalog (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/681

### [page] Build a Data Mesh with Knowledge Catalog
Source: https://www.skills.google/paths/16/course_templates/681
ID: `ab216b0d69c15452` | Provenance: `extracted_page`

# Build a Data Mesh with Knowledge Catalog

Origen: https://www.skills.google/paths/16/course_templates/681

Course

# Build a Data Mesh with Knowledge Catalog

1 hour

Introductory

Updated 6 months ago

Start

14

Complete the introductory **Build a Data Mesh with Knowledge Catalog** skill badge to demonstrate skills in the following: building a data mesh with Knowledge Catalog to facilitate data security, governance, and discovery on Google Cloud. You practice and test your skills in tagging assets, assigning IAM roles, and assessing data quality in Knowledge Catalog.

Skill badges validate your practical knowledge on specific products through hands-on labs and challenge assessments. Earn a badge by completing a course or jump straight into the challenge lab to get your badge today. Badges prove your proficiency, enhance your professional profile, and ultimately lead to increased career opportunities. Visit your [profile](/profile/badges) to track badges you’ve earned.

Ready for a challenge?

Fast-track your way to a new badge

Learn more

Start challenge

## 01. Knowledge Catalog: Qwik Start - Console (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/681/labs/629080

### [page] GSP1143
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

### [page] GSP1143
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

### [page] GSP1143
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

### [page] GSP1143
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

### [page] GSP1143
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

### [page] GSP1143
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

### [page] GSP1143
Source: https://www.skills.google/paths/16/course_templates/681/labs/629080
ID: `f22e9ae321f9cdb8` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated September 29, 2026**

**Lab Last Tested September 29, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 02. Create and Add Aspects to Knowledge Catalog Assets (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/681/labs/629081

### [page] GSP1145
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

### [page] GSP1145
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

### [page] GSP1145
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

### [page] GSP1145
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

### [page] GSP1145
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

### [page] GSP1145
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

### [page] GSP1145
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

## 03. Implementing Security in Knowledge Catalog (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/681/labs/629082

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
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

### [page] GSP1157
Source: https://www.skills.google/paths/16/course_templates/681/labs/629082
ID: `45ccc9d5cab68283` | Provenance: `extracted_page`

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated June 24, 2026**

**Lab Last Tested June 24, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 04. Assessing Data Quality with Knowledge Catalog (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/681/labs/629083

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `9934df66bb3870a0` | Provenance: `extracted_page`

# GSP1158

Origen: https://www.skills.google/paths/16/course_templates/681/labs/629083

#### Checkpoints

Create a lake, zone, and asset

Check my progress

/ 20

Query BigQuery table to review data quality

Check my progress

/ 20

Create and upload a data quality specification file

Check my progress

/ 20

Define and run a data quality job

Check my progress

/ 20

Review data quality results in BigQuery

Check my progress

/ 20

Create a lake, zone, and asset

Check my progress

/ 20

Query BigQuery table to review data quality

Check my progress

/ 20

Create and upload a data quality specification file

Check my progress

/ 20

Define and run a data quality job

Check my progress

/ 20

Review data quality results in BigQuery

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1158

## Overview

[Knowledge Catalog](https://cloud.google.com/products/knowledge-catalog) is an intelligent data fabric that enables organizations to centrally discover, manage, monitor, and govern their data across data lakes, data warehouses, and data marts to power analytics at scale.

A valuable feature of Knowledge Catalog is the ability to define and run data quality checks on Knowledge Catalog assets such as BigQuery tables and Cloud Storage files. Using [Data quality tasks](https://cloud.google.com/dataplex/docs/data-quality-tasks-overview), you can integrate data quality checks into everyday workflows by validating data that is part of a data production pipeline, regularly monitoring the quality of your data against a set of criteria, and building data quality reports for regulatory requirements.

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `a1649067ab27227b` | Provenance: `extracted_page`

In this lab, you learn how to assess data quality using Knowledge Catalog by creating a custom data quality specification file and using it to define and run a data quality job on BigQuery data.

### What you'll do

- Create a Knowledge Catalog lake, zone, and asset.
- Query a BigQuery table to review data quality.
- Create and upload a data quality specification file.
- Define and run a data quality job.
- Review the results of a data quality job.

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

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `43b69afff85a0697` | Provenance: `extracted_page`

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

### Activate Cloud Shell

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `6fee53704b479987` | Provenance: `extracted_page`

Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources.

1. Click **Activate Cloud Shell** at the top of the Google Cloud console.
2. Click through the following windows:

- Continue through the Cloud Shell information window.
   - Authorize Cloud Shell to use your credentials to make Google Cloud API calls.

When you are connected, you are already authenticated, and the project is set to your **Project\_ID**, . The output contains a line that declares the **Project\_ID** for this session:

Your Cloud Platform project in this session is set to {{{project\_0.project\_id | "PROJECT\_ID"}}}

`gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

3. (Optional) You can list the active account name with this command:

gcloud auth list

4. Click **Authorize**.

**Output:**

ACTIVE: \*
ACCOUNT: {{{user\_0.username | "ACCOUNT"}}}
To set the active account, run:
$ gcloud config set account `ACCOUNT`

5. (Optional) You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project = {{{project\_0.project\_id | "PROJECT\_ID"}}}

**Note:** For full documentation of `gcloud`, in Google Cloud, refer to [the gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

### Enable Dataproc API

1. In the Google Cloud console title bar, enter **Cloud Dataproc API** in the **Search** field and then click **Cloud Dataproc API** from the search results.
2. Click **Enable** if it isn't already enabled.

## Task 1. Create a lake, zone, and asset in Knowledge Catalog

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `5b6dbd1a0a990c90` | Provenance: `extracted_page`

To define and run data quality tasks, you need some Knowledge Catalog resources.

In this task, you create a new Knowledge Catalog lake to store ecommerce customer information, add a raw zone to the lake, and then attach a pre-created BigQuery dataset as a new asset in the zone.

### Create a lake

1. In the Google Cloud console, in the **Navigation menu** () > View All Products, navigate to **Analytics** > **Knowledge Catalog**.

If prompted `Welcome to the new Knowledge Catalog experience`, click **Close**.

2. Under **Manage lakes**, click **Manage**.
3. Click **Create lake**.
4. Enter the required information below to create a new lake. Leave all other fields as the default values:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | `Ecommerce Lake` |
| **Region** |  |

5. Click **Create**.

It can take up to 3 minutes for the lake to be created.

### Add a zone to the lake

1. On the **Manage** tab, click the name of your lake.
2. Click **Add Zone**.
3. Enter the required information below to create a new zone. Leave all other fields as the default values:

| **Property** | **Value** |
| --- | --- |
| **Display Name** | **Customer Contact Raw Zone** |
| **Type** | **Raw zone** |
| **Data locations** | **Regional** |

4. Click **Create**.

It can take up to 2 minutes for the zone to be created.

**Note:** You can perform the next task once the status of the zone is **Active**.

### Attach an asset to a zone

1. On the **Zones** tab, click **Customer Contact Raw Zone**.
2. On the **Assets** tab, click **Add Asset**.
3. Click **Add an asset**.
4. Enter the required information below to attach a new asset. Leave other fields as the default values.

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `a8659bffdd20d4d4` | Provenance: `extracted_page`

| **Property** | **Value** |
| --- | --- |
| **Type** | **BigQuery dataset** |
| **Display Name** | **Contact Info** |
| **Dataset** | **.customers** |

5. Click **Done**.
6. Click **Continue**.
7. For **Discovery settings**, select **Inherit** to inherit the Discovery settings from the zone level, and then click **Continue**.
8. Click **Submit**.

Click **Check my progress** to verify the objective.
Create a lake, zone, and asset in Knowledge Catalog

## Task 2. Query a BigQuery table to review data quality

This lab uses two pre-created BigQuery datasets:

- **customers**: Contains one table named **contact\_info**, which contains contact information for customers such as a customer ID, name, email, and more. This is the table that you explore and check for data quality issues throughout this lab.
- **customers\_dq\_dataset**: Does not contain any tables. When you define a data quality job in a later task, you use this dataset as the destination for a new table containing the data quality job results.

In this task, you query the **customers** dataset to identify data quality issues to include as checks in a data quality job. You also specify the **customers\_dq\_dataset** dataset to store data quality job results in a later task.

### Open the BigQuery console

1. In the Google Cloud Console, select **Navigation menu** > **BigQuery**.

The **Welcome to BigQuery in the Cloud Console** message box opens. This message box provides a link to the quickstart guide and the release notes.

2. Click **Done**.

The BigQuery console opens.

### Query the **contact\_info** table

1. In the **Data Explorer** pane, click the expander arrow next to your project ID, (), to list the contents.

You should see the three datasets:

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `4dc39ec4dfda567a` | Provenance: `extracted_page`

- **customer\_contact\_raw\_zone**
- **customers**
- **customers\_dq\_dataset**

2. In the SQL Editor, click **SQL query** (+). Paste the following query, and then click **Run**:

SELECT \* FROM `{{{project\_0.project\_id}}}.customers.contact\_info`
ORDER BY id
LIMIT 50

This query selects 50 records from the original table and orders the records by the customer id in the results.

3. Scroll through the results in the **Results** pane.

Notice that some records are missing customer IDs or have incorrect emails, which can make it difficult to manage customer orders.

Click **Check my progress** to verify the objective.
Query BigQuery table to review data quality

## Task 3. Create and upload a data quality specification file

Knowledge Catalog data quality check requirements are defined using the [CloudDQ](https://github.com/GoogleCloudPlatform/cloud-data-quality) YAML specification files. Once created, the YAML specification file is uploaded to a Cloud Storage bucket that is made accessible to the data quality job.

The [YAML file](https://github.com/GoogleCloudPlatform/cloud-data-quality/blob/main/REFERENCE.md) has four keys sections:

- A list of rules to run (either pre-defined or customized rules).
- Row filters to select a subset of data for validation.
- Rule bindings to apply the defined rules to the table(s).
- Optional rule dimensions to specify the types of the rules that the YAML file can contain.

In this task, you define a new YAML specification file for data quality checks that identify null customer IDs and emails in the specified BigQuery table. You also specify a pre-created BigQuery dataset named **customer\_dq\_dataset** to store the data quality results in a table named **dq\_results**.

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `35fdeb6a30b1a50e` | Provenance: `extracted_page`

After you define the file, you upload it to a pre-created Cloud Storage bucket for use in a later task to run the data quality job.

### Create the data quality specification file

1. In Cloud Shell, run the following command to create a new empty file for the data quality specification:

nano dq-customer-raw-data.yaml

2. Paste the following code into the file:

rules:
- nonNullExpectation: {}
column: id
dimension: COMPLETENESS
threshold: 1
- regexExpectation:
regex: '^[^@]+[@]{1}[^@]+$'
column: email
dimension: CONFORMANCE
ignoreNull: true
threshold: .85
postScanActions:
bigqueryExport:
resultsTable: projects/{{{project\_0.project\_id | Project ID}}}/datasets/customers\_dq\_dataset/tables/dq\_results

3. Review the code to identify the two primary data quality rules that are defined in this file.

The `dq-customer-raw-data.yaml` specifies two rules:

- The first rule refers to the completeness dimension such as null values.
- The second rule refers to the conformance dimension such as invalid values.

In this file, the two rules are bound to specific table columns:

- The first rule binding binds a **notNullExpectation** rule to the **id** column of the **contact\_info** table with a threshold of 100%, which validates if the ID column has any NULL values.
- The second rule binding binds a **regexExpectation** rule to the **email** column of the **contact\_info** table with a threshold of 85%, which checks for valid emails.

4. Enter `CTRL+X`, then `Y`, to save and close the file.

### Upload the file to Cloud Storage

- In Cloud Shell, run the following command to upload the file to a Cloud Storage bucket:

gcloud storage cp dq-customer-raw-data.yaml gs://{{{project\_0.project\_id | Project ID}}}-bucket

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `06d0935ba950c686` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create and upload a data quality specification file

## Task 4. Define and run an auto data quality job in Knowledge Catalog

The data quality process uses a data quality specification YAML file to run a data quality job and generates data quality metrics that are written to a BigQuery dataset.

In this task, you define and run an [auto data quality](https://cloud.google.com/dataplex/docs/use-auto-data-quality#gcloud) job using the data quality specification YAML file in Cloud Storage. When you define the job, you also specify the **customer\_dq\_dataset** dataset to store the data quality results.

1. In Cloud Shell, run the following command to create a data quality scan:

gcloud dataplex datascans create data-quality customer-orders-data-quality-job \
--project={{{project\_0.project\_id | Project ID}}} \
--location={{{project\_0.default\_region | Region}}} \
--data-source-resource="//bigquery.googleapis.com/projects/{{{project\_0.project\_id | Project ID}}}/datasets/customers/tables/contact\_info" \
--data-quality-spec-file="gs://{{{project\_0.project\_id | Project ID}}}-bucket/dq-customer-raw-data.yaml"

**Note:** In this lab, the Compute Engine default service account has been preconfigured to have the appropriate IAM roles and permissions. For more information, review the Knowledge Catalog documentation titled [Create a service account](https://cloud.google.com/dataplex/docs/check-data-quality#create-a-service-account).

2. Return to the console and navigate to **Knowledge Catalog**.
3. Under **Govern**, click **Data profiling & quality**.
4. Click **customer-orders-data-quality-job**.
5. Click **Run Now**.

**Note:** It can take several minutes for the job to run.

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `a3d67ae5725b910d` | Provenance: `extracted_page`

Once the job is complete, notice that it's status is **1 dimension 1 rule failed**.

6. Click **View results**.

Notice that data quality rule for the **email** column is **Passed**, but for the **id** column, it is **Failed**. This is expected because:

- The rule for the **id** column is a `Null Check` with a threshold of `100%`. This means that for the rule to pass, all rows must have a value for the id. In this case, `10%` rows of **id** column of the **contact\_info** table are having `null` values. Hence, this rule is getting **Failed**.
- The rule for the **email** column is a `Regex Check` with a threshold of `85%`. This means that the rule will fail, if `15%` of the records have an invalid email format. In this case, `~10.5%` rows of **email** column of the **contact\_info** table are having invalid email. Hence this rule is getting **Passed**.

Click **Check my progress** to verify the objective.
Define and run a data quality job in Knowledge Catalog

## Task 5. Review data quality results in BigQuery

In this task, you review the tables in the **customers\_dq\_dataset** to identify records that are missing customer ID values or have an invalid values for emails.

1. Return to **BigQuery**, and in the **Data Explorer** pane, expand the arrow next to your project ID to list the contents:
2. Click the expander arrow next to the **customer\_dq\_dataset** dataset.
3. Click the **dq\_results** table.
4. Click the **Preview** tab to see the results.
5. Scroll to the column named **rule\_failed\_records\_query**.
6. Copy the first query; it starts with `WITH`.
7. Click **SQL query** (+). Copy and paste the query into the SQL Editor and click **Run**.

### [page] GSP1158
Source: https://www.skills.google/paths/16/course_templates/681/labs/629083
ID: `7f2cacca251f6f37` | Provenance: `extracted_page`

The results of the query identify that there are 10 records in the **contact\_info** table that are missing ID values. Notice `null` in each entry in the id column.
8. Repeat steps 5-7 to copy and run the second query (for the **VALID\_EMAIL** rule results) from the **rule\_failed\_records\_query** column.

The results of the query provide the email values in the **contact\_info** table that are not valid. Notice the actual invalid entries (such as `"hicks"`, `"example.com"`, or `"@"`) in each row of the `email` column.

Click **Check my progress** to verify the objective.
Review data quality results in BigQuery table

## Congratulations!

You assessed data quality using Knowledge Catalog by creating a custom data quality specification file and using it to run a data quality job on a BigQuery table.

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on November 3, 2026**

**Lab Last Tested November 3, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 05. Build a Data Mesh with Knowledge Catalog: Challenge Lab (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/681/labs/629084

### [page] GSP514
Source: https://www.skills.google/paths/16/course_templates/681/labs/629084
ID: `67e9a47a9c60b546` | Provenance: `extracted_page`

# GSP514

Origen: https://www.skills.google/paths/16/course_templates/681/labs/629084

#### Checkpoints

Create a Knowledge Catalog lake with two zones and two assets

Check my progress

/ 20

Create an aspect type and add an aspect to a zone

Check my progress

/ 20

Assign a Knowledge Catalog IAM role to another user

Check my progress

/ 20

Create and upload a data quality specification file

Check my progress

/ 20

Define and run a data quality job

Check my progress

/ 20

Create a Knowledge Catalog lake with two zones and two assets

Check my progress

/ 20

Create an aspect type and add an aspect to a zone

Check my progress

/ 20

Assign a Knowledge Catalog IAM role to another user

Check my progress

/ 20

Create and upload a data quality specification file

Check my progress

/ 20

Define and run a data quality job

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP514

## Overview

In a challenge lab you’re given a scenario and a set of tasks. Instead of following step-by-step instructions, you will use the skills learned from the labs in the course to figure out how to complete the tasks on your own! An automated scoring system (shown on this page) will provide feedback on whether you have completed your tasks correctly.

When you take a challenge lab, you will not be taught new Google Cloud concepts. You are expected to extend your learned skills, like changing default values and reading and researching error messages to fix your own mistakes.

To score 100% you must successfully complete all tasks within the time period!

### [page] GSP514
Source: https://www.skills.google/paths/16/course_templates/681/labs/629084
ID: `0cc3de989413f7ba` | Provenance: `extracted_page`

This lab is recommended for students who have enrolled in the [Build a Data Mesh with Knowledge Catalog](https://www.skills.google/course_templates/681) skill badge. Are you ready for the challenge?

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

## Challenge scenario

You are just starting your junior data engineer role. So far you have been helping teams create and manage Knowledge Catalog assets.

You are expected to have the skills and knowledge for these tasks.

### Your challenge

### [page] GSP514
Source: https://www.skills.google/paths/16/course_templates/681/labs/629084
ID: `c2b6783d17c56461` | Provenance: `extracted_page`

You are asked to help a newly formed development team with building a new data mesh using Knowledge Catalog. Specifically, you need to create a Knowledge Catalog lake with multiple zones and assets. You also need to create aspects types and add aspects to assets in the new lake, and assess data quality; you receive the following request to complete the following tasks:

- Create a Knowledge Catalog lake with two zones and two assets.
- Create an aspect type for protected data and add an aspect to a zone.
- Assign a Knowledge Catalog IAM role to another user.
- Create and upload a data quality specification file to Cloud Storage.
- Define and run a data quality job in Knowledge Catalog.

Some standards you should follow:

- Ensure that any needed APIs (such as Cloud Dataplex API and Managed Service for Apache Spark serverless) are successfully enabled.
- Create all resources in the  region, unless otherwise directed.

Each task is described in detail below, good luck!

## Task 1. Create a Knowledge Catalog lake with two zones and two assets

**Note:** For all tasks in this challenge lab, create the resources in the  region, unless otherwise directed.

The Cloud Storage bucket and BigQuery dataset for step 2 have been pre-created in this lab.

1. Create a Knowledge Catalog lake named **Sales Lake** with two regional zones:

- Raw zone named **Raw Customer Zone**
- Curated zone named **Curated Customer Zone**

2. Attach one pre-created asset to each zone:

- To the raw zone, attach the Cloud Storage bucket named **-customer-online-sessions** as a new asset named **Customer Engagements**.
- To the curated zone, attach the BigQuery dataset named **.customer\_orders** as a new asset named **Customer Orders**.

**Helpful hint for creating a Knowledge Catalog lake!**

### [page] GSP514
Source: https://www.skills.google/paths/16/course_templates/681/labs/629084
ID: `8f71a378b37f8628` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Create a Knowledge Catalog lake with two zones and two assets

## Task 2. Create an aspect type and add an aspect to a zone

1. Create an aspect type named **Protected Customer Data Aspect** with two enumerated fields:

- First field named **Raw Data Flag** with two values: **Yes** and **No**.
- Second field named **Protected Contact Information Flag** with two values: **Yes** and **No**.

2. Add this aspect to the **Raw Customer Zone** using a value of **Yes** for both flags.

**Helpful hint for creating and applying aspect types!**

Click **Check my progress** to verify the objective.
Create an aspect type and add an aspect to a zone

## Task 3. Assign a Knowledge Catalog IAM role to another user

- Using the principle of least privilege, assign the appropriate Knowledge Catalog IAM role to User 2 () that allows them to upload new Cloud Storage files to the Knowledge Catalog asset named **Customer Engagements**.

**Helpful hint for assigning Knowledge Catalog IAM roles!**

Click **Check my progress** to verify the objective.
Assign a Knowledge Catalog IAM role to another user

## Task 4. Create and upload a data quality specification file to Cloud Storage

The Cloud Storage bucket for step 2 has been pre-created in this lab.

1. Create a data quality specification file named **dq-customer-orders.yaml** with the following specifications:

- **NOT NULL** rule applied (with a threshold of 100%) to the **user\_id** column of the **customer\_orders.ordered\_items** table
- **NOT NULL** rule applied (with a threshold of 100%) to the **order\_id** column of the **customer\_orders.ordered\_items** table
- BigQuery destination table for the results: **.orders\_dq\_dataset.results**

### [page] GSP514
Source: https://www.skills.google/paths/16/course_templates/681/labs/629084
ID: `71fc3f30ba8fc10e` | Provenance: `extracted_page`

2. Upload the file to the Cloud Storage bucket named **-dq-config**.

**Helpful hint for creating data quality specification files!**

Click **Check my progress** to verify the objective.
Create and upload a data quality specification file

## Task 5. Define and run an auto data quality job in Knowledge Catalog

The BigQuery dataset for step 1 has been pre-created in this lab.

1. Define a auto data quality job using the **dq-customer-orders.yaml** file with the following specifications:

| **Property** | **Value** |
| --- | --- |
| **Data Quality Job Name** | **customer-orders-data-quality-job** |
| **Source Data** | **.customer\_orders.ordered\_items** |
| **User service account** | **Compute Engine default service account** |

2. Run the auto data quality job immediately.

It can take several minutes for the job to run. You may need to refresh the page to see that the job has run successfully.

**Helpful hint for defining and running the data quality jobs!**

Click **Check my progress** to verify the objective.
Define and run a data quality job in Knowledge Catalog

## Congratulations!

You built a Data Mesh by creating a Knowledge Catalog lake with multiple zones and assets, creating aspect types and adding aspects to assets, and assessing data quality.

### Earn your next skill badge

This self-paced lab is part of the [Build a Data Mesh with Knowledge Catalog](https://www.skills.google/course_templates/681) skill badge. Completing this skill badge course earns you the badge above, to recognize your achievement. Share your badge on your resume and social platforms, and announce your accomplishment using #GoogleCloudBadge.

### [page] GSP514
Source: https://www.skills.google/paths/16/course_templates/681/labs/629084
ID: `9633497b3cf12cb5` | Provenance: `extracted_page`

This skill badge course is part of Google Cloud’s [Data Engineer](https://www.skills.google/paths/16) learning path. If you have already completed the other skill badge courses in this learning path, search the catalog for other skill badge in which you can enroll.

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated July 23, 2026**

**Lab Last Tested July 23, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

