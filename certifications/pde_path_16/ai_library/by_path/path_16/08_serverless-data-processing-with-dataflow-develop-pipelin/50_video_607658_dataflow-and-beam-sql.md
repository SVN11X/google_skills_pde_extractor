# Dataflow and Beam SQL

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607658` (kind: `video`, order: 50)
- Chunks: 6 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607658, https://www.youtube.com/watch?v=dviDsKFIwjg

## [page] Dataflow SQL and DataFrames - Dataflow and Beam SQL | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607658
ID: `665559c00b2969ee` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Dataflow and Beam SQL | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607658

Previous

Mark as completed
Next

## [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 0.32-122.54s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=0s
ID: `e9bce97dfb9a9f07` | Provenance: `whisper_hq`

Hi again! My name is David Sabat at Inter, and I work as outbound product manager for data analytics at Google Cloud. This module is part of the Dataflow Developing Pipelines course, and we are going to introduce two new APIs to represent your business logic in Veeam, SQL and DataFrames. Let's start with SQL, available in our Dataflow runner and also within the Veeam SDK. You might remember this slide from the schema section, where one of the key takeaways was that by understanding the structure of pipelines records, we can provide much more concise APIs for data processing. Do you remember what API is used by database folks since the 70s? SQL, that's right. Have you ever wondered why? Let's discuss briefly. SQL reduces boilerplate code and is easy to understand by implementing simple SQL statements describing your transformations. It can also automatically optimize the pipeline execution. SQL planners can actually optimize on every execution, probably more so than our handwritten code. And workers are also able to perform further optimizations. SQL is a domain-specific language used in programming and designed for managing data held in a relational database management system. Or more relevant here, for stream processing in a relational data stream management system. The data is accessed through relational algebra, where, for example, projections are used to pick a subset of the columns to query, filters to apply certain conditions to the rows being returned, and finally, apply aggregation via the group by clause. It includes also syntax to operate on nested structures. Okay, don't worry about reading the code here. This is just to show you how verbose it can be to write a join in the Java SDK. You might remember the example that was used to introduce

## [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 122.54-238.94s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=122s
ID: `fa177a727a21183a` | Provenance: `whisper_hq`

schemas in the other section. The important part is to understand what a join is. Fundamentally, this is joining two datasets to obtain one output dataset. Let's now show why Dataflow SQL can help you to implement your data processing pipelines. Again, see the amount of lines of code required to implement a join in the Java SDK without using schemas and SQL. Most of the extra code is required to annotate types, mapping key values, and so on. If we use instead the Scala SDK with SCIO, developed by Spotify and available as open source apache license we can reduce the code verbosity significantly thanks to lambdas and type inference features from scala with sql we are providing the ability to translate the business logic written in sql back to apache being primitives to be executed in our data flow serverless service in a scalable and overall concise way what are we trying to do here. We can see in this slide how these primitives are derived and chained together in a directed acyclic graph to execute our logic. Before we go into detail about Dataflow SQL, let's first distinguish some important components associated with the personas and their user journeys or how they interact with the service. First, a data analyst will typically start interacting with historical data in the BigQuery UI, running SQL statements on historical data to test their hypothesis about what happened right from the past typically reference referred as batch data after testing on historical data they will ideally want to test the same business logic in the form of sql statements over real time this time switching to the data flow sql ui to test the same logic over real time data involves very few changes nice lastly once the data analysis is

## [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 238.94-366.06s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=238s
ID: `84ea91f77bec1e1f` | Provenance: `whisper_hq`

happy with the logic, they will be able to pass those SQL statements to the data engineer, who will be able to implement them with little change in the form of SQL transforms inside the Beam Java SDK. Please note that Beam SQL and Dataflow SQL are effectively identical, but while Beam SQL offers a programmatic interface, Dataflow SQL also offers a UI interface. Let's work through this journey together. First, we begin with the common denominator, which is BIM SQL. It allows a BIM user to query bounded and unbounded P collections with SQL statements, also referred to as querying data in batch and streaming mode. Your SQL query is embedded using SQL transforms, an encapsulation segment of a BIM pipeline similar to P transforms. You can freely mix SQL transforms and other p-transforms in your pipeline if needed, so that's quite handy. It also supports UDF or user-defined functions. Beam SQL includes the following dialects to interpret SQL statements, which we will cover later. Apache Calcite SQL and Google Zeta SQL. Finally, it integrates schema p-collections and also supports windowing when aggregating unbounded data. As mentioned earlier, Beam SQL supports two dialects to understand the relational algebra. The Beam Calcite SQL is a variant of Apache Calcite, a dialect widespread in big data processing, compatible with Apache Flink SQL, for example. Beam Calcite SQL is the default Beam SQL dialect and supports Java UDFs, among other mature features. Beam's Zeta SQL is more compatible with BigQuery, so it's especially useful in pipelines that write to or read from BigQuery tables, for example when using the Dataflow SQL UI writing to BigQuery. Now, let's talk about Dataflow SQL. Dataflow SQL integrates with Apache Beam SQL

## [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 366.06-497.26s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=366s
ID: `c0107ebf485cae1e` | Provenance: `whisper_hq`

and supports a variant of the Zeta SQL query syntax, using SQL transforms in a Dataflow Flex template, but all transparent to you, the user. You can actually write your SQL logic through the UI or gcloud client command line. Zeta SQL provides the same dialect as BigQuery standard SQL. And lastly, it can optionally be used as a long-running batch engine. As you might remember from the personas we described, one of the core use cases for DataFlow SQL is to help data analysts query streaming data using a common language, SQL. A typical use case will select from PubSub, join with the batch data, aggregate some metrics over a particular window, and finally publish to BigQuery or PubSub topic. It's also worth mentioning that the DataFlow SQL is not only restricted to GCP native services like BigQuery or PubSub. We are also planning to integrate with many others like Kafka and Bigtable or HBase. As we described earlier, data analysts can use their existing SQL skills to develop and run streaming pipelines from the BigQuery web UI. You don't need to set up an SDK environment or know how to program in Java or Python. By using the familiar BigQuery UI, one could easily join streams such as PubSub with snapshot datasets. BigQuery tables are an example, but Kafka and Bigtable are also coming soon as already mentioned. You can query your streams at static datasets with SQL by associating schemas with objects such as tables, files, and cloud PubSub topics. You create a job and specify the output location, For example, writing your results into BigQuery tables for analysis and dashboarding. This is just as simple as selecting Dataflow as the execution engine for SQL statements, using the BigQuery web UI and your destination dataset and table.

## [video_transcript] Video dviDsKFIwjg
Source: https://www.youtube.com/watch?v=dviDsKFIwjg
Time: 498.22-570.66s | https://www.youtube.com/watch?v=dviDsKFIwjg&t=498s
ID: `88065933491d0200` | Provenance: `whisper_hq`

Remember always to ensure the original endpoint, sources, and destination are within the same region if possible. You can directly access the Dataflow UI to monitor the underlying Dataflow job running your query. In case you want to launch Dataflow SQL jobs programmatically, instead of relying on the UI, there is also an option to use the gcloud command tool for authoring jobs through the Dataflow SQL client. The Dataflow SQL interface is integrated with gcloud to give you that capability through your command line interface. Finally, as described in the user journeys, the data engineer will be able to apply the SQL logic implemented by the data analyst within existing pipelines. In this case, note the use of pcollection as a table name. Named tuples can also be accessed by name. And before closing this section, you can see here a simplified version of the Dataflow template being submitted when using the Dataflow SQL UI. Actually, data engineers are free to actually implement a similar template to be able to encapsulate all that logic from the data analyst in a more programmatic and scalable way.

