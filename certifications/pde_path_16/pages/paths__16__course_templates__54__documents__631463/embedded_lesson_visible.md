## Real-world lakehouse architectures and migration

Real-world lakehouse architectures and migration

You’ve covered the core components of a modern data lakehouse on Google Cloud, from governance and security to advanced analytics and machine learning. Now, you will bring it all together by examining recommended architectural patterns and discussing how a company like Cymbal might migrate from a traditional data architecture to a lakehouse.

While every organization’s needs are unique, there are proven patterns for building a lakehouse on Google Cloud.

The medallion architecture

This architecture organizes data into three distinct zones: Bronze, Silver, and Gold.
Select each tab to learn more.

BRONZE ZONE (RAW DATA)
SILVER ZONE (CLEANSED AND CONFORMED DATA)
GOLD ZONE (CURATED BUSINESS-LEVEL DATA)

This is the landing zone for all raw data. For Cymbal, this would include:

Clickstream data from their website, streamed in real-time through Pub/Sub and landing in a Cloud Storage bucket.

Batch exports of transactional data from their e-commerce database, saved as CSV or Avro files in Cloud Storage.

JSON data from their social media marketing campaigns.

The data in the bronze zone is normally immutable; it's a historical record of what was received.

Migration strategies

For a company like Cymbal, which might be running on a traditional on-premises data warehouse like Teradata or Hadoop, migrating to a cloud-native lakehouse is a significant project. A complete, one-time migration is often too risky and disruptive. Instead, a phased, use-case-driven approach is usually more successful.

1
2
3
4
5
1 of 6
Migration strategy

Let's review potential migration strategy for Cymbal.

START
2 of 6
Step 1
Establish the foundation

The first step is to set up the core infrastructure on Google Cloud.

This includes:

Setting up a Google Cloud project with the appropriate IAM permissions and networking.

Creating Cloud Storage buckets for the Bronze, Silver, and Gold zones.

Setting up Knowledge Catalog to manage metadata and governance across the new lakehouse.

3 of 6
Step 2
Start with a high-impact use case

Instead of migrating everything at once, Cymbal could pick one specific business problem to solve. A great candidate would be marketing analytics.

This is an area where having access to both structured and unstructured data can provide significant value.

4 of 6
Step 3
Migrate the data

For the marketing analytics use case, they would need to migrate relevant data.

This could involve:

Using BigQuery Data Transfer Service to set up recurring transfers of their existing sales and customer data from their on-premises warehouse to BigQuery.

Setting up a data pipeline with a tool like Dataflow to ingest new, real-time clickstream data into their Cloud Storage Bronze zone.

5 of 6
Step 4
Build the new pipelines and reports

With the data flowing into Google Cloud, they can start building the new data pipelines to populate their Silver and Gold zones.

The marketing team can then build new dashboards and reports in a tool like Looker, pointing them to the new Gold tables in BigQuery.

6 of 6
Step 5
Decommission and iterate

Once the new marketing analytics solution is running successfully and business users approve the solution, they can decommission the old on-premises marketing reports. This demonstrates value and builds momentum for the next phase of the migration.

They can then repeat this process for other use cases, such as supply chain optimization or financial reporting, gradually migrating more workloads to the cloud.

CONTINUE