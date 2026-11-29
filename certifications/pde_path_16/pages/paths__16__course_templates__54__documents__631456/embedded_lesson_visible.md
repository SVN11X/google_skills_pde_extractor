## Introducing Lakehouse and external tables

Introducing Lakehouse and external tables

In previous lessons, you learned how BigQuery acts as a highly scalable and efficient cornerstone for your modern data warehouse. But the reality for most enterprises, including our example company Cymbal, is that valuable data exists in many places and formats.

Data warehouse vs. data lake

Historically, enterprise data was managed in two distinct ways: the data warehouse - the traditional standard for decades - perfect for structured, curated data used for business intelligence, and the data lake, emerging around 2010 as low-cost repository for storing vast amounts of raw data in any format.

This separation, while logical, often leads to significant challenges. It creates data silos, making it difficult to analyze different types of data together. It requires building complex ETL pipelines to move and duplicate data from the lake to the warehouse, which introduces latency and increases costs. It also complicates data governance, as you have to manage security and access policies across two different systems. To solve these problems, a new architectural pattern has emerged: the lakehouse.

Lakehouse architecture

A lakehouse architecture combines the key benefits of both worlds: the low-cost, flexible storage of a data lake with the powerful querying, transaction management, and governance features of a data warehouse, all within a single, unified system. On Google Cloud, the service that makes this powerful architecture a reality is Lakehouse.

Lakehouse and external tables

Lakehouse acts as a storage engine and connector that allows you to extend the capabilities of BigQuery to your data in object storage, like Cloud Storage. Lakehouse lets you create tables in BigQuery that do not hold the data themselves but instead point to the data files living in your data lake. These are called external tables.

Let's consider how Cymbal can use this.

Cymbal's data science team stores raw, semi-structured web server log files in JSON format in a Cloud Storage bucket. To analyze this clickstream data, they would historically need a complex data pipeline to parse and load the data into BigQuery.

With Lakehouse, the process is much simpler. You can create a Lakehouse external table directly on top of the JSON files in Cloud Storage. Now, you can use the familiar BigQuery SQL interface to query this clickstream data instantly, as if it were a native BigQuery table.

You can even join this external table with a native BigQuery sales table to discover correlations between website behavior and purchasing habits, without ever moving or duplicating data.

Governance and security

One of the most powerful features of Lakehouse is how it centralizes governance and security. You can apply fine-grained security controls, including row-level and column-level security, directly on the Lakehouse tables within BigQuery. This is enabled through access delegation.

When you create a Lakehouse table, you associate it with a service account that has permission to read the underlying data in Cloud Storage. The end-user querying the table only needs permission on the BigQuery table, not on the Cloud Storage bucket. This means Cymbal's governance team can grant a marketing analyst access to query only specific columns, like product_page_url and timestamp, while masking sensitive PII columns like ip_address. The analyst gets the data they need, but can never bypass BigQuery security controls to access the raw files in the lake.

CONTINUE