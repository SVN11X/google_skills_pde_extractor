# Introduction to the BigQuery Data Transfer Service Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/dts-introduction?hl=en

- On this page
- [Supported data sources](#supported_data_sources)
  - [Data delivery SLO considerations](#data_delivery_slo_considerations)
- [Supported regions](#supported_regions)
- [Using reservation slots with data transfers](#using_reservation_slots_with_data_transfers)
- [Pricing](#pricing)
- [Quotas](#quotas)
- [Troubleshoot transfer configurations](#troubleshoot-transfer-configurations)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Supported data sources](#supported_data_sources)
  - [Data delivery SLO considerations](#data_delivery_slo_considerations)
- [Supported regions](#supported_regions)
- [Using reservation slots with data transfers](#using_reservation_slots_with_data_transfers)
- [Pricing](#pricing)
- [Quotas](#quotas)
- [Troubleshoot transfer configurations](#troubleshoot-transfer-configurations)
- [What's next](#whats_next)

# Introduction to the BigQuery Data Transfer Service Stay organized with collections Save and categorize content based on your preferences.

The BigQuery Data Transfer Service lets you automate scheduled, managed data transfers
into [BigQuery](/bigquery/docs/introduction). After you
configure a data transfer, the BigQuery Data Transfer Service automatically loads data
into BigQuery on a regular basis.
You can also initiate data backfills to recover from outages or gaps,
perform [dataset copies](/bigquery/docs/copying-datasets), and run
[scheduled queries](/bigquery/docs/scheduling-queries). You can't use
BigQuery Data Transfer Service to transfer data out of BigQuery.

To configure and manage transfers, you can use the
[Google Cloud console](/bigquery/docs/bigquery-web-ui), the
[bq command-line tool](/bigquery/docs/reference/bq-cli-reference), or the
[BigQuery Data Transfer Service API](/bigquery/docs/reference/datatransfer/rest). The
**Pipelines & Connections** page also provides a
[streamlined workflow](/bigquery/docs/pipeline-connection-page)
([preview](https://cloud.google.com/products/#product-launch-stages)) for
creating transfers. To receive service updates, subscribe to the
[BigQuery DTS announcements
group](https://groups.google.com/g/bigquery-dts-announcements).

## Supported data sources

The BigQuery Data Transfer Service supports loading data from the following data sources:

| Category | Data source |
| --- | --- |
| Cloud storage | [Amazon Simple Storage Service (Amazon S3)](/bigquery/docs/s3-transfer-intro) |
| Cloud storage | [Azure Blob Storage](/bigquery/docs/blob-storage-transfer-intro) |
| Cloud storage | [Cloud Storage](/bigquery/docs/cloud-storage-transfer-overview) |
| Databases and data warehouses | [Amazon Redshift](/bigquery/docs/migration/redshift) |
| Databases and data warehouses | [Apache Hive Metastore](/bigquery/docs/hdfs-data-lake-transfer) |
| Databases and data warehouses | [Microsoft SQL Server](/bigquery/docs/sqlserver-transfer-intro) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Databases and data warehouses | [MySQL](/bigquery/docs/mysql-transfer-intro) |
| Databases and data warehouses | [Oracle](/bigquery/docs/oracle-transfer-intro) |
| Databases and data warehouses | [PostgreSQL](/bigquery/docs/postgresql-transfer-intro) |
| Databases and data warehouses | [Snowflake](/bigquery/docs/migration/snowflake-transfer) |
| Databases and data warehouses | [Teradata](/bigquery/docs/migration/teradata) |
| Google services | [Campaign Manager](/bigquery/docs/doubleclick-campaign-transfer) |
| Google services | [Comparison Shopping Service (CSS) Center](/bigquery/docs/css-center-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Google services | [Display & Video 360](/bigquery/docs/display-video-transfer) |
| Google services | [Google Ad Manager](/bigquery/docs/doubleclick-publisher-transfer) |
| Google services | [Google Ads](/bigquery/docs/google-ads-transfer) |
| Google services | [Google Analytics 4](/bigquery/docs/google-analytics-4-transfer) |
| Google services | [Google Merchant Center](/bigquery/docs/merchant-center-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Google services | [Google Play](/bigquery/docs/play-transfer) |
| Google services | [Search Ads 360](/bigquery/docs/search-ads-transfer) |
| Google services | [YouTube Channel](/bigquery/docs/youtube-channel-transfer) |
| Google services | [YouTube Content Owner](/bigquery/docs/youtube-content-owner-transfer) |
| Marketing platforms | [Facebook Ads](/bigquery/docs/facebook-ads-transfer-intro) |
| Marketing platforms | [HubSpot](/bigquery/docs/hubspot-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Marketing platforms | [Klaviyo](/bigquery/docs/klaviyo-transfer-intro) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Marketing platforms | [Mailchimp](/bigquery/docs/mailchimp-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Payment platforms | [PayPal](/bigquery/docs/paypal-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Payment platforms | [Shopify](/bigquery/docs/shopify-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| Payment platforms | [Stripe](/bigquery/docs/stripe-transfer) ([Preview](https://cloud.google.com/products#product-launch-stages)) |
| SaaS platforms | [Salesforce](/bigquery/docs/salesforce-transfer-intro) |
| SaaS platforms | [Salesforce Marketing Cloud](/bigquery/docs/sfmc-transfer) |
| SaaS platforms | [ServiceNow](/bigquery/docs/servicenow-transfer) |

### Data delivery SLO considerations

The [Data Delivery SLO](https://cloud.google.com/bigquery/sla?e=48754805)
applies to automatically scheduled data transfers using the
BigQuery Data Transfer Service from sources within Google Cloud.

For data transfers involving third-party or non-Google Cloud sources, service
outages with these sources can impact performance with the BigQuery Data Transfer Service.
As such, the Data Delivery SLO does not apply to BigQuery Data Transfer Service data
transfers from non-Google Cloud sources.

## Supported regions

Like BigQuery, the BigQuery Data Transfer Service is a
[multi-regional resource](/docs/geography-and-regions#regional_resources), with many additional single regions available.

A BigQuery dataset's locality is specified when you
[create a destination dataset](/bigquery/docs/datasets) to store the data
transferred by the BigQuery Data Transfer Service. When you set up a transfer, the
transfer configuration itself is set to the same location as the destination
dataset. The BigQuery Data Transfer Service processes and stages data in the same
location as the destination dataset.

The BigQuery Data Transfer Service supports data transfers from any region where your data
is stored to any location where your destination dataset is located.

For detailed information about transfers and region compatibility for
BigQuery Data Transfer Service, see [Dataset locations and transfers](/bigquery/docs/dts-locations).
For supported regions for BigQuery, see [Dataset locations](/bigquery/docs/locations#supported_locations).

## Using reservation slots with data transfers

Jobs triggered by the BigQuery Data Transfer Service only use reservation slots if the
project, folder, or organization is assigned to a reservation with any of the
following [job types](/bigquery/docs/reservations-workload-management#assignments):

- Query jobs using `QUERY`
- Load jobs using `PIPELINE`

Jobs that [copy datasets](/bigquery/docs/managing-datasets#copy-datasets)
don't use reservation slots.

## Pricing

For information on BigQuery Data Transfer Service pricing, see the
[Pricing](https://cloud.google.com/bigquery/pricing) page.

Once data is transferred to BigQuery, standard
BigQuery [storage](https://cloud.google.com/bigquery/pricing#storage) and
[query](https://cloud.google.com/bigquery/pricing#queries) pricing applies.

## Quotas

For information on BigQuery Data Transfer Service quotas, see the
[Quotas and limits](/bigquery/quotas) page.

## Troubleshoot transfer configurations

For information about resolving issues with BigQuery Data Transfer Service, see
[Troubleshoot transfer configurations](/bigquery/docs/transfer-troubleshooting).

## What's next

- To learn how to create a transfer, see the documentation for your
  [data source](#supported_data_sources).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-30 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-30 UTC."],[],[]]
