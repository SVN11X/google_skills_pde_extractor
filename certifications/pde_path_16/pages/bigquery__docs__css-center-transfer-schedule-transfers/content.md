# Schedule a Comparison Shopping Service Center Transfer Stay organized with collections Save and categorize content based on your preferences.

Origen: https://docs.cloud.google.com/bigquery/docs/css-center-transfer-schedule-transfers

- On this page
- [Limitations](#limitations)
  - [CSS Center data access and authorization](#data-access-auth)
- [Before you begin](#before_you_begin)
- [Required permissions](#required_permissions)
  - [Required BigQuery roles](#bq-roles)
  - [Required CSS Center roles](#cssc-roles)
- [Set up a CSS Center transfer](#transfer-setup)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Reference](https://docs.cloud.google.com/bigquery/quotas)

Was this helpful?


- On this page
- [Limitations](#limitations)
  - [CSS Center data access and authorization](#data-access-auth)
- [Before you begin](#before_you_begin)
- [Required permissions](#required_permissions)
  - [Required BigQuery roles](#bq-roles)
  - [Required CSS Center roles](#cssc-roles)
- [Set up a CSS Center transfer](#transfer-setup)

# Schedule a Comparison Shopping Service Center Transfer Stay organized with collections Save and categorize content based on your preferences.

**Preview**

This product is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
[Service Specific
Terms](/terms/service-terms#1).
Pre-GA products are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** To get support or provide feedback for Comparison Shopping Service (CSS) Center
transfers with BigQuery Data Transfer Service, contact [gmc-transfer-preview@google.com](mailto:gmc-transfer-preview@google.com).

This document shows you how to schedule and manage recurring load jobs for
CSS Center reporting data using the [BigQuery Data Transfer Service](/bigquery/docs/dts-introduction).

## Limitations

Some reports might have their own constraints, such as different windows of
support for historical backfills. The products and product issues report does
not support backfills.

Products and product issues data in BigQuery doesn't represent the
real-time view of Google Merchant Center accounts associated with your
CSS Center account. The products and product issues data in
BigQuery can have a latency of up to one hour.

Data exported for a CSS Center account will only contain information about
the merchants who have agreed to share their information with their
associated CSS. For more information, see
[How a CSS can access your Merchant Center account](https://support.google.com/merchants/answer/13438603).

### CSS Center data access and authorization

A user of a CSS Center can only access information from
Merchant Center accounts based on the level of access provided to
that user by the Merchant Center account. As a result, a
CSS Center transfer only includes merchant data that a user of the
CSS Center has access to. For more information, see
[How a CSS can access your Merchant Center account](https://support.google.com/merchants/answer/13438603).

You can configure the access rights of a CSS user by
[configuring the user's access in the CSS Center as a CSS admin](https://support.google.com/css-center/answer/9773473).

## Before you begin

Before you create a CSS Center data transfer:

- [Enable the BigQuery Data Transfer Service](/bigquery/docs/enable-transfer-service).
- [Create a BigQuery dataset](/bigquery/docs/datasets)
  to store the CSS Center data.
  - For dataset region, we support using the default option, Multi-region, in
    either US or EU.
  - If you want to create a dataset in a specific region, the CSS Center
    data transfer is only supported in the following regions:
  - `us-east4 (Northern Virginia)`,
  - `asia-northeast1 (Tokyo)`,
  - `asia-southeast1 (Singapore)`,
  - `australia-southeast1 (Sydney)`,
  - `europe-north1 (Finland)`,
  - `europe-west2 (London)`,
  - `europe-west6 (Zurich)`.
- You must have your CSS domain ID in order to create a CSS Center data transfer.
- If you intend to setup transfer run notifications for Pub/Sub, you
  must have `pubsub.topics.setIamPolicy` permissions. Pub/Sub
  permissions are not required if you only set up email notifications. For more
  information, see
  [BigQuery Data Transfer Service Run Notifications](/bigquery/docs/transfer-run-notifications).

## Required permissions

Ensure that you have granted the following permissions.

### Required BigQuery roles

To get the permissions that
you need to create a BigQuery Data Transfer Service data transfer,
ask your administrator to grant you the
[BigQuery Admin](/iam/docs/roles-permissions/bigquery#bigquery.admin)  (`roles/bigquery.admin`) IAM role on your project.
For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

This predefined role contains
the permissions required to create a BigQuery Data Transfer Service data transfer. To see the exact permissions that are
required, expand the **Required permissions** section:

#### Required permissions

The following permissions are required to create a BigQuery Data Transfer Service data transfer:

- BigQuery Data Transfer Service permissions:
  - `bigquery.transfers.update`
  - `bigquery.transfers.get`
- BigQuery permissions:
  - `bigquery.datasets.get`
  - `bigquery.datasets.getIamPolicy`
  - `bigquery.datasets.update`
  - `bigquery.datasets.setIamPolicy`
  - `bigquery.jobs.create`

You might also be able to get
these permissions
with [custom roles](/iam/docs/creating-custom-roles) or
other [predefined roles](/iam/docs/roles-overview#predefined).

For more information, see [Grant `bigquery.admin` access](/bigquery/docs/enable-transfer-service#grant_bigqueryadmin_access).

### Required CSS Center roles

You must have access to the CSS Center account that is used in the transfer
configuration.

## Set up a CSS Center transfer

To create a data transfer for CSS Center reporting:

[Console](#console)  [bq](#bq)  [API](#api)

1. Go to the Data transfers page in the Google Cloud console.

   [Go to Data transfers](https://console.cloud.google.com/bigquery/transfers)
2. Click add **Create transfer**.
3. On the **Create Transfer** page:

   - In the **Source type** section, for **Source**, choose
     **Google CSS Center**.
   - In the **Transfer config name** section, for **Display name**, enter a
     name for the data transfer such as `My Transfer`. The transfer name can
     be any value that lets you identify the transfer if you need to modify
     it later.
   - The **Schedule options** section is not configurable. CSS Center
     data transfers are scheduled to run once every 24 hours.
   - In the **Destination settings** section, for **Destination dataset**,
     choose the dataset that you created to store your data.
   - In the **Data source details** section, for **CSS ID**, enter your CSS
     domain ID.
   - Select the report(s) that you would like to transfer. See
     [Supported reports](/bigquery/docs/css-center-transfer#supported_reports)
     for more details.
   - (Optional) In the **Notification options** section:

     - Click the toggle to enable email notifications. When you enable this
       option, the transfer administrator receives an email notification
       when a transfer run fails.
     - For **Select a Pub/Sub topic**, choose your
       [topic](/pubsub/docs/overview#types) name or click **Create a topic**.
       This option configures Pub/Sub run
       [notifications](/bigquery/docs/transfer-run-notifications) for your
       data transfer.
4. Click **Save**.

Enter the `bq mk` command and supply the transfer creation flag —
`--transfer_config`. The following flags are also required:

- `--data_source`
- `--target_dataset`
- `--display_name`
- `--params`

You can also supply the `--project_id` flag to specify a particular
project. If `--project_id` isn't specified, the default project is used.

```
bq mk \
--transfer_config \
--project_id=project_id \
--target_dataset=dataset \
--display_name=name \
--params='parameters' \
--data_source=data_source
```

Where:

- project\_id is your project ID.
- dataset is the target dataset for the data transfer configuration.
- name is the display name for the data transfer configuration. The
  transfer name can be any value that lets you identify the
  transfer if you need to modify it later.
- parameters contains the parameters for the created data transfer
  configuration in JSON format. For example:
  `--params='{"param":"param_value"}'`.
  - `css_id`: the CSS domain ID.
  - `export_products`: whether or not to transfer product
    and product issues data. This parameter is included by default, even if
    you don't specify the `export_products` parameter. We recommend
    that you include this parameter explicitly and set it to `true`.
- data\_source is the data source — `css_center`.

**Caution:** You cannot configure notifications by using the
command-line tool.

For example, the following command creates a CSS Center data transfer
named `My Transfer` using CSS domain ID `1234` and target dataset
`mydataset`. The data transfer is created in your default project.

```
bq mk \
--transfer_config \
--target_dataset=mydataset \
--display_name='My Transfer' \
--params='{"css_id":"1234","export_products":"true","export_regional_inventories":"true","export_local_inventories":"true","export_price_benchmarks":"true","export_best_sellers":"true"}' \
--data_source=css_center
```

The first time you run the command, you receive a message like the
following:

`[URL omitted] Please copy and paste the above URL into your web browser and
follow the instructions to retrieve an authentication code.`

Follow the instructions in the message and paste the authentication code on
the command line.

Use the [`projects.locations.transferConfigs.create`](/bigquery/docs/reference/datatransfer/rest/v1/projects.locations.transferConfigs/create)
method and supply an instance of the [`TransferConfig`](/bigquery/docs/reference/datatransfer/rest/v1/projects.locations.transferConfigs#TransferConfig)
resource.

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
