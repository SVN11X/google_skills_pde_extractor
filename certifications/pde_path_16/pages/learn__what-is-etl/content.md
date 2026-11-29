# What is ETL?

Origen: https://cloud.google.com/learn/what-is-etl

# What is ETL?

ETL stands for extract, transform, and load and is a traditionally accepted way for organizations to combine data from multiple systems into a single database, data store, data warehouse, or data lake. ETL can be used to store legacy data, or—as is more typical today—aggregate data to analyze and drive business decisions.

Organizations have been using ETL for decades. But what’s new is that both the sources of data, as well as the target databases, are now moving to the cloud.

Additionally, we’re seeing the emergence of streaming ETL pipelines, which are now unified alongside batch pipelines—that is, pipelines handling continuous streams of data in real time versus data handled in aggregate batches. Some enterprises run continuous streaming processes with batch backfill or reprocessing pipelines woven into the mix.

Learn about Google Cloud’s portfolio of services enabling ETL including [BigQuery Data Transfer Service](https://cloud.google.com/bigquery/docs/dts-introduction), [Dataflow](https://cloud.google.com/dataflow/), [Dataform](https://cloud.google.com/dataform) and [Managed Service for Apache Spark](https://cloud.google.com/products/managed-service-for-apache-spark).

Ready to get started? New customers get [$300 in free credits](https://console.cloud.google.com/freetrial) to spend on Google Cloud.

Get started for free

Dataflow for Real-time ETL and Integration

# ETL defined

ETL describes the end-to-end process by which a company takes its full breadth of data—structured and unstructured and managed by any number of teams from anywhere in the world—and gets it to a state where it’s actually useful for business purposes.

Today’s modern ETL solutions must cope with the accelerating volume and speed of data. Additionally, the ability to ingest, enrich, and manage transactions, and support both structured and unstructured data in real time from any source—whether on-premises or in the cloud—are now basic requirements for today’s enterprise ETL solutions.

## Why is ETL important?

ETL (Extract, Transform, Load) has been a cornerstone of data integration for decades, and remains relevant in modern data architectures. ETL offers several potential advantages:

- **Data quality:** Data quality and consistency are often improved in ETL processes through cleansing and transformation steps.
- **Data governance:** ETL can help enforce data governance policies by ensuring that data is transformed and loaded into the target system in a consistent and compliant manner.
- **Legacy systems:** ETL is often used to integrate data from legacy systems that may not be compatible with modern data architectures.
- **Complex transformations:** ETL frameworks provide specialized transformation capabilities for complex data manipulation. Open-source compute engines like [Apache Spark](https://cloud.google.com/learn/what-is-apache-spark) process complex DataFrame joins, aggregations, and custom business logic across distributed partitions before loading data into a target store.

### How cloud-based ETL works

### Extraction

Extraction is the process of retrieving data from one or more sources—online, on-premises, legacy, SaaS, or others. After the retrieval, or extraction, is complete, the data is loaded into a staging area.

### Transformation

Transformation involves taking that data, cleaning it, and putting it into a common format, so it can be stored in a targeted database, data store, data warehouse, or data lake. Cleaning typically involves taking out duplicate, incomplete, or obviously erroneous records.

### Loading

Loading is the process of inserting that formatted data into the target database, data store, data warehouse, or data lake.

## ETL vs. ELT

While ETL and ELT serve as data integration methods, their distinction lies in the timing of data transformation. ETL processes data by transforming it prior to loading it into the destination system. In ELT, data is loaded into the target system in its raw format and then transformed.

The choice between ETL and ELT depends on several factors, including:

- **Data volume:** ELT is generally better suited for large volumes of data because it leverages the processing power of cloud data warehouses.
- **Data complexity:** ETL is often used for complex transformations that require specialized tools and expertise.
- **Target system:** ELT is best suited for cloud-based data warehouses and data lakes that have the processing power to handle transformations.
- **Skills and resources:** ETL requires specialized skills and resources for building and maintaining transformation pipelines. ELT may be easier to implement because it leverages the resources of cloud data warehouses.

### Solve your business challenges with Google Cloud

New customers get $300 in free credits to spend on Google Cloud.

Get started

Talk to a Google Cloud sales specialist to discuss your unique challenge in more detail.

Contact us

### ETL use cases

ETL is an important way to bring all relevant data together in one place to make it actionable—to analyze it and enable executives, managers, and other stakeholders to make informed business decisions based on it. ETL is commonly used to do the following:

### Data warehousing

A data warehouse is a database where data from various sources is combined so that it can be collectively analyzed for business purposes. ETL is often used to move data to a data warehouse.

### Machine learning and artificial intelligence

Machine learning (ML) is a way of making sense of data without explicitly programming analytical models. Instead, the system learns from data using artificial-intelligence techniques. ETL can be used to move the data into a single location for ML purposes.

### Marketing data integration

Marketing data integration involves moving all your marketing data—such as customer, social networking, and web-analytics data—into one place, so you can analyze it and develop future plans. ETL is used to collect and prepare marketing data.

### IoT data integration

IoT is the collection of connected devices capable of gathering and transmitting data through sensors embedded in hardware. IoT devices can include factory equipment, network servers, smartphones, or a broad range of other machines—even wearables and implanted devices. ETL helps move data from multiple IoT sources to a single place where you can analyze it.

### Database replication

Database replication takes data from your source databases—like Oracle, Cloud SQL for MySQL, Microsoft SQL Server, Cloud SQL for PostgreSQL, MongoDB, or others—and copies it into your cloud data warehouse. This can be a one-time operation or an ongoing process as your data is updated, and ETL can be used to replicate the data.

### Cloud migration

Companies are moving their data and applications from on-premises to the cloud to save money, make their applications more scalable, secure their data, and  and take advantage of AI innovations where ETL is commonly used to run these migrations.

## Related products and services

Google Cloud offers a portfolio of services for ETL including [Cloud Data Fusion](https://cloud.google.com/data-fusion), [Dataflow](https://cloud.google.com/dataflow/), and [Managed Service for Apache Spark](/products/managed-service-for-apache-spark).

- [Data analytics logo

  Managed Service for Apache Spark

  Fully managed environment for running distributed open-source Apache Spark ETL pipelines using serverless execution or managed clusters.](https://cloud.google.com/products/managed-service-for-apache-spark)
- [Dataflow

  Unified stream and batch data processing that's serverless, fast, and cost-effective.](https://cloud.google.com/dataflow)
- [Dataform

  A tool for collaboratively building, testing, and documenting SQL data transformation.](https://cloud.google.com/dataform)
- [BigQuery

  Serverless, highly scalable, and cost-effective multi-cloud data to AI platform designed for business agility.](https://cloud.google.com/bigquery)
- [BigQuery Data Preparation

  An AI-powered solution with intelligent suggestions for cleaning, transforming, and enriching data.](https://cloud.google.com/bigquery/docs/data-prep-introduction)

#### Take the next step

Start building on Google Cloud with $300 in free credits and 20+ always free products.

Get started for free

- ##### Need help getting started?

  [Contact sales](https://cloud.google.com/contact/)
- ##### Work with a trusted partner

  [Find a partner](https://cloud.withgoogle.com/partners/)
- ##### Continue browsing

  [See all products](https://cloud.google.com/products/)
