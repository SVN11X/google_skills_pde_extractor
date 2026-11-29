# Datastream

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650784` (kind: `video`, order: 16)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650784, https://www.youtube.com/watch?v=Yre_Ku5vgO0

## [page] Data Replication and Migration - Datastream | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650784
ID: `acb1e47a204a9456` | Provenance: `extracted_page`

# Data Replication and Migration - Datastream | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650784

Previous

Mark as completed
Next

## [video_transcript] Video Yre_Ku5vgO0
Source: https://www.youtube.com/watch?v=Yre_Ku5vgO0
Time: 1.9-111.2s | https://www.youtube.com/watch?v=Yre_Ku5vgO0&t=1s
ID: `e020783b059c4a72` | Provenance: `whisper_hq`

Data Stream enables continuous replication of your on-premises or multi-cloud relational databases, such as Oracle, MySQL, PostgresSQL, or SQL Server into Google Cloud. Data Stream offers change data capture options for historical backfill, or allows you to just propagate new changes, with data landing in Cloud Storage or BigQuery for analytics. You have flexibility in connectivity options, and can selectively replicate data at the schema, table, or column level. DataStream enables real-time data replication from source systems for various use cases. It supports direct replication into BigQuery for analytics, allows custom data processing in Dataflow before loading into BigQuery, and facilitates event-driven architectures. Additionally, DataStream can be used with Dataflow templates for seamless database replication and migration tasks, making it a versatile tool for integrating data into Google cloud. Datastream taps into the source database's write-ahead log to capture and process changes for propagation downstream. Datastream supports reading the logging mechanisms for the specific source database, such as log miner for Oracle, binary log for MySQL, Postgres, SQL's logical decoding, and transaction logs from SQL Server. These change events, such as inserts, updates, and deletes are then processed by Datastream and transformed into structured formats like Avro or JSON, ready for storage in Google Cloud, typically in BigQuery tables, enabling near real-time data replication for analytics and other use cases. DataString event messages contain two main sections, generic metadata and payload. Metadata provides context about the data, like source table, timestamps, and related information.

## [video_transcript] Video Yre_Ku5vgO0
Source: https://www.youtube.com/watch?v=Yre_Ku5vgO0
Time: 111.2-223.55s | https://www.youtube.com/watch?v=Yre_Ku5vgO0&t=111s
ID: `aab9033032b9056b` | Provenance: `whisper_hq`

Payload contains the actual data changes in a key-value format, reflecting column names and their corresponding values. This structure allows for efficient and organized data replication and tracking of changes. Data stream event messages also include source specific metadata in addition to generic metadata and payload. This metadata provides context about the data's origin within the source system, including details like the database name, schema, table, change type, such as insert and other system specific identifiers. This additional information helps track data lineage and understand the context of changes replicated from the source database. DataStream simplifies data replication by using unified data types to map between different source and destination databases. This means that regardless of whether your source data is in Oracle as number, MySQL as decimal, Hostgres SQL as numeric, or SQL Server as decimal, DataStream will consistently represent it as decimal during replication. When this data lands in Google Cloud, it can be further transformed into format-specific data types in different file types or destinations, such as Avro as decimal, JSON as number, or stored natively in BigQuery tables as numeric. This ensures data type consistency and compatibility across different database systems, streamlining the data replication process. In summary, Google Cloud offers several data migration and replication options. The gcloud storage command is suitable for smaller, online transfers. Storage Transfer Service handles larger online transfers efficiently. Transfer Appliance is ideal for massive offline data migrations, and DataStream provides continuous, online replication of structured data, supporting both batch and streaming velocities.

## [video_transcript] Video Yre_Ku5vgO0
Source: https://www.youtube.com/watch?v=Yre_Ku5vgO0
Time: 223.55-228.95s | https://www.youtube.com/watch?v=Yre_Ku5vgO0&t=223s
ID: `6b9964461a8852b2` | Provenance: `whisper_hq`

Choose the option that best fits your data size, transfer type, and data availability requirements.

