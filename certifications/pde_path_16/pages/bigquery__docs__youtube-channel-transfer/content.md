# Load YouTube Channel data into BigQuery Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/youtube-channel-transfer

- On this page
- [Connector overview](#connector_overview)
- [Data ingestion from YouTube Channel transfers](#data-ingestion)
  - [Refresh windows](#refresh)
- [Limitations](#limitations)
- [Before you begin](#before_you_begin)
- [Required permissions](#required_permissions)
  - [Required BigQuery roles](#bq-roles)
  - [Required YouTube Channel roles](#yt-roles)
- [Set up a YouTube Channel transfer](#set_up_a_youtube_channel_transfer)
- [Query your data](#query_your_data)
- [Troubleshoot YouTube Channel transfer setup](#troubleshoot)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Reference](https://docs.cloud.google.com/bigquery/quotas)

Was this helpful?


- On this page
- [Connector overview](#connector_overview)
- [Data ingestion from YouTube Channel transfers](#data-ingestion)
  - [Refresh windows](#refresh)
- [Limitations](#limitations)
- [Before you begin](#before_you_begin)
- [Required permissions](#required_permissions)
  - [Required BigQuery roles](#bq-roles)
  - [Required YouTube Channel roles](#yt-roles)
- [Set up a YouTube Channel transfer](#set_up_a_youtube_channel_transfer)
- [Query your data](#query_your_data)
- [Troubleshoot YouTube Channel transfer setup](#troubleshoot)

# Load YouTube Channel data into BigQuery Stay organized with collections Save and categorize content based on your preferences.

You can load data from YouTube Channel to BigQuery using the
[BigQuery Data Transfer Service](/bigquery/docs/dts-introduction) for YouTube Channel connector. With the
BigQuery Data Transfer Service, you can schedule recurring transfer jobs that
add your latest data from YouTube Channel to
BigQuery.

## Connector overview

The BigQuery Data Transfer Service for the YouTube Channel connector supports the following options for your data transfer.

| Data transfer options | Support |
| --- | --- |
| Supported reports | The YouTube Channel connector supports the transfer of data from [Channel reports](https://developers.google.com/youtube/reporting/v1/reports/channel_reports). The YouTube Channel connector supports the [June 18, 2018](https://developers.google.com/youtube/reporting/revision_history#june-18,-2018) API version.  For information about how YouTube Channel reports are transformed into BigQuery tables and views, see [YouTube Channel report transformation](/bigquery/docs/youtube-channel-transformation). |
| Repeat frequency | The YouTube Channel connector supports daily data transfers.    By default, data transfers are scheduled at the time when the data transfer is created. You can configure the time of data transfer when you [set up your data transfer](#set_up_a_youtube_channel_transfer). |
| Refresh window | The YouTube Channel connector retrieves YouTube Channel data from up to 1 day at the time the data transfer is run.    For more information, see [Refresh windows](#refresh). |
| Backfill data availability | [Run a data backfill](/bigquery/docs/working-with-transfers#manually_trigger_a_transfer) to retrieve data outside of your scheduled data transfer. You can retrieve data as far back as the data retention policy on your data source allows.    YouTube reports containing historical data are available for 30 days from the time that they are generated. (Reports that contain non-historical data are available for 60 days.) For more information, see [Historical data](https://developers.google.com/youtube/reporting/v1/reports/#historical-data). |

## Data ingestion from YouTube Channel transfers

When you transfer data from a YouTube Channel into BigQuery, the
data is loaded into BigQuery tables that are partitioned by date.
The table partition that the data is loaded into corresponds to the date from
the data source. If you schedule multiple transfers for the same date,
BigQuery Data Transfer Service overwrites the partition for that specific date with
the latest data. Multiple transfers in the same day or running backfills don't
result in duplicate data, and partitions for other dates are not affected.

### Refresh windows

A *refresh window* is the number of days that a data transfer retrieves data
when a data transfer occurs. For example, if the refresh window is three days
and a daily transfer occurs, the BigQuery Data Transfer Service retrieves all data from
your source table from the past three days. In this
example, when a daily transfer occurs, the BigQuery Data Transfer Service creates a new
BigQuery destination table partition with a copy of your source table data
from the current day, then automatically triggers backfill runs to update the
BigQuery destination table partitions with your source table data from the
past two days. The automatically triggered backfill runs will either overwrite
or incrementally update your BigQuery destination table,
depending on whether or not incremental updates are supported in the
BigQuery Data Transfer Service connector.

When you run a data transfer for the first time, the data transfer retrieves all
source data available within the refresh window. For example, if the refresh
window is three days and you run the data transfer for the first time, the
BigQuery Data Transfer Service retrieves all source data within three days.

To retrieve data outside the refresh window, such as historical data, or to
recover data from any transfer outages or gaps, you can initiate or schedule a
[backfill run](/bigquery/docs/working-with-transfers#manually_trigger_a_transfer).

## Limitations

- The minimum frequency that you can schedule a data transfer for is once every
  24 hours. By default, a data transfer starts at the time that you create the
  transfer. However, you can configure the data transfer start time when you
  [set up your transfer](/bigquery/docs/youtube-channel-transfer#set_up_a_youtube_channel_transfer).
- The BigQuery Data Transfer Service does not support incremental data transfers during a
  YouTube Content Owner transfer. When you specify a date for a data transfer,
  all of the data that is available for that date is transferred.
- You cannot create a YouTube Channel data transfer if you are signed in as a
  federated identity. You can only create a YouTube Channel transfer while
  signed in using a Google Account.
- You can only transfer data from the YouTube Channel associated
  to the Google Account that creates the data transfer. For more information,
  see [Authorization considerations for YouTube Channel
  transfers](/bigquery/docs/dts-authentication-authorization#youtube_channel_transfers).

## Before you begin

Before you create a YouTube Channel data transfer:

- Verify that you have completed all actions required to
  [enable the BigQuery Data Transfer Service](/bigquery/docs/enable-transfer-service).
- [Create a BigQuery dataset](/bigquery/docs/datasets)
  to store the YouTube data.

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

### Required YouTube Channel roles

You must have ownership of the YouTube Channel.

## Set up a YouTube Channel transfer

Setting up a YouTube Channel data transfer requires a:

- **Table Suffix**: A user-friendly name for the channel provided by you when
  you set up the data transfer. The suffix is appended to the job ID to create the
  table name, for example reportTypeId\_suffix. The suffix is used to
  prevent separate transfers from writing to the same tables. The table suffix
  must be unique across all transfers that load data into the same dataset, and
  the suffix should be short to minimize the length of the resulting table name.

If you use the
[YouTube Reporting API](https://developers.google.com/youtube/reporting/v1/reference/rest/)
and have existing reporting jobs, the BigQuery Data Transfer Service loads your report
data. If you don't have existing reporting jobs, setting up the transfer
automatically enables YouTube reporting jobs.

To create a YouTube Channel data transfer:

[Console](#console)  [bq](#bq)  [API](#api)  [Java](#java)

1. Go to the Data transfers page in the Google Cloud console.

   [Go to Data transfers](https://console.cloud.google.com/bigquery/transfers)
2. Click add **Create transfer**.
3. On the **Create Transfer** page:

   - In the **Source type** section, for **Source**, choose
     **YouTube Channel**.
   - In the **Transfer config name** section, for **Display name**, enter a
     name for the data transfer such as `My Transfer`. The transfer name can
     be any value that lets you identify the transfer if you need to modify
     it later.
   - In the **Schedule options** section:

     - For **Repeat frequency**, choose an option for how often to run the
       data transfer. If you select **Days**, provide a valid time in UTC.
     - If applicable, select either **Start now** or **Start at set time**,
       and provide a start date and run time.
   - In the **Destination settings** section, for **Destination dataset**,
     choose the dataset you created to store your data.
   - In the **Data source details** section:

     - For **Table suffix**, enter a suffix such as `MT`.
     - Check the box for **Configure jobs** to allow BigQuery to
       manage YouTube reporting jobs for you. If there are YouTube reports
       that don't yet exist for your account, new reporting jobs are
       created to enable them.
   - (Optional) In the **Notification options** section:

     - Click the toggle to enable email notifications. When you enable this
       option, the transfer administrator receives an email notification
       when a transfer run fails.
     - For **Select a Pub/Sub topic**, choose your
       [topic](/pubsub/docs/overview#types) name or click
       **Create a topic**. This option configures Pub/Sub run
       [notifications](/bigquery/docs/transfer-run-notifications) for your
       data transfer.
4. Click **Save**.

Enter the `bq mk` command and supply the transfer creation flag —
`--transfer_config`. The following flags are also required:

- `--data_source`
- `--target_dataset`
- `--display_name`
- `--params`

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
- dataset is the target dataset for the transfer configuration.
- name is the display name for the transfer configuration. The
  data transfer name can be any value that lets you identify the
  transfer if you need to modify it later.
- parameters contains the parameters for the created transfer
  configuration in JSON format. For example:
  `--params='{"param":"param_value"}'`. For
  YouTube Channel data transfers, you must supply the `table_suffix` parameter. You
  may optionally set the `configure_jobs` parameter to `true` to allow the
  BigQuery Data Transfer Service to manage YouTube reporting jobs for you. If there are
  YouTube reports that don't exist for your channel, new reporting
  jobs are created to enable them.
- data\_source is the data source — `youtube_channel`.

**Caution:** You cannot configure notifications using the command-line
tool.

You can also supply the `--project_id` flag to specify a particular
project. If `--project_id` isn't specified, the default project is used.

For example, the following command creates a YouTube Channel data transfer named
`My Transfer` using table suffix `MT`, and target dataset `mydataset`. The
data transfer is created in the default project:

```
bq mk \
--transfer_config \
--target_dataset=mydataset \
--display_name='My Transfer' \
--params='{"table_suffix":"MT","configure_jobs":"true"}' \
--data_source=youtube_channel
```

**Caution:** When you create a YouTube Channel transfer using the command-line
tool, the transfer configuration is set up using the
[default value](/bigquery/docs/youtube-channel-transfer#connector_overview)
for **Schedule**.

Use the [`projects.locations.transferConfigs.create`](/bigquery/docs/reference/datatransfer/rest/v1/projects.locations.transferConfigs/create)
method and supply an instance of the [`TransferConfig`](/bigquery/docs/reference/datatransfer/rest/v1/projects.locations.transferConfigs#TransferConfig)
resource.

Before trying this sample, follow the Java setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Java API
reference documentation](/java/docs/reference/google-cloud-bigquery/latest/overview).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
import com.google.api.gax.rpc.ApiException;
import com.google.cloud.bigquery.datatransfer.v1.CreateTransferConfigRequest;
import com.google.cloud.bigquery.datatransfer.v1.DataTransferServiceClient;
import com.google.cloud.bigquery.datatransfer.v1.ProjectName;
import com.google.cloud.bigquery.datatransfer.v1.TransferConfig;
import com.google.protobuf.Struct;
import com.google.protobuf.Value;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;

// Sample to create youtube channel transfer config.
public class CreateYoutubeChannelTransfer {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    final String projectId = "MY_PROJECT_ID";
    String datasetId = "MY_DATASET_ID";
    String tableSuffix = "_test";
    Map<String, Value> params = new HashMap<>();
    params.put("table_suffix", Value.newBuilder().setStringValue(tableSuffix).build());
    TransferConfig transferConfig =
        TransferConfig.newBuilder()
            .setDestinationDatasetId(datasetId)
            .setDisplayName("Your Youtube Channel Config Name")
            .setDataSourceId("youtube_channel")
            .setParams(Struct.newBuilder().putAllFields(params).build())
            .build();
    createYoutubeChannelTransfer(projectId, transferConfig);
  }

  public static void createYoutubeChannelTransfer(String projectId, TransferConfig transferConfig)
      throws IOException {
    try (DataTransferServiceClient client = DataTransferServiceClient.create()) {
      ProjectName parent = ProjectName.of(projectId);
      CreateTransferConfigRequest request =
          CreateTransferConfigRequest.newBuilder()
              .setParent(parent.toString())
              .setTransferConfig(transferConfig)
              .build();
      TransferConfig config = client.createTransferConfig(request);
      System.out.println("Youtube channel transfer created successfully :" + config.getName());
    } catch (ApiException ex) {
      System.out.print("Youtube channel transfer was not created." + ex.toString());
    }
  }
}
```

**Note:** If you are setting up YouTube reporting jobs for the first time, you will
experience a delay of up to 48 hours before your first reports are ready. For
more information, see
[Create a reporting job](https://developers.google.com/youtube/reporting/v1/reports/#step-3-create-a-reporting-job)
in the YouTube Reporting API documentation.

When you save the transfer configuration, the YouTube Channel
connector automatically triggers a transfer run according to your schedule
option. With every transfer run, the YouTube Channel connector
transfers all available data from the YouTube Channel associated
with the user credentials that created this data transfer.

For more information about the data included in each
YouTube Channel transfer, see [Authorization considerations for
YouTube Channel
transfers](/bigquery/docs/dts-authentication-authorization#youtube_channel_transfers).

To manually run a data transfer outside of your regular schedule, you can start
a [backfill run](/bigquery/docs/working-with-transfers#manually_trigger_a_transfer).

## Query your data

When your data is transferred to BigQuery, the data is
written to ingestion-time partitioned tables. For more information, see
[Introduction to partitioned tables](/bigquery/docs/partitioned-tables).

If you query your tables directly instead of using the auto-generated views, you
must use the `_PARTITIONTIME` pseudocolumn in your query. For more information,
see [Querying partitioned tables](/bigquery/docs/querying-partitioned-tables).

## Troubleshoot YouTube Channel transfer setup

If you are having issues setting up your data transfer, see
[YouTube transfer issues](/bigquery/docs/transfer-troubleshooting#youtube_transfer_issues)
in [Troubleshooting transfer configurations](/bigquery/docs/transfer-troubleshooting).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
