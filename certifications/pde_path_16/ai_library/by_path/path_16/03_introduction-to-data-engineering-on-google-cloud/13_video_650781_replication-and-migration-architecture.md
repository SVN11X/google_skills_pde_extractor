# Replication and Migration Architecture

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650781` (kind: `video`, order: 13)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650781, https://www.youtube.com/watch?v=I2TvLoi6U34

## [page] Data Replication and Migration - Replication and Migration Architecture | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650781
ID: `8cf0f7fd466801c8` | Provenance: `extracted_page`

# Data Replication and Migration - Replication and Migration Architecture | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650781

Previous

Mark as completed
Next

## [video_transcript] Video I2TvLoi6U34
Source: https://www.youtube.com/watch?v=I2TvLoi6U34
Time: 1.9-105.5s | https://www.youtube.com/watch?v=I2TvLoi6U34&t=1s
ID: `38e7d947276a920e` | Provenance: `whisper_hq`

The replicate and migrate stage of a data pipeline focuses on the tools and options to bring data from external or internal systems into Google Cloud for further refinement. Google Cloud provides a comprehensive suite of tools to migrate and replicate your data. Start replicating and migrating data by using tools like the gcloud storage command, transfer appliance, storage transfer service, or data stream. You can then transform the data as needed before finally storing it within Google Cloud. Data can originate from on-premises or multi-cloud environments, including file systems, object stores, HDFS, and relational databases. Google Cloud offers options for one-off transfers, scheduled replications, and change data capture, ultimately landing data in cloud storage or BigQuery. Google Cloud provides additional workload migration with options for various database types. database migration service for seamless transitions from Oracle, MySQL, PostgreSQL, and SQL Server. For other data formats or complex migrations, use ETL tools like Dataflow with a wide range of templates that handle NoSQL or non-relational databases. Your target destination can be Cloud SQL, AlloyDB, or BigQuery depending on your needs. The ease of migrating data depends heavily on data size and network bandwidth. With one terabyte of data, a 100 gigabits per second network takes about two minutes to transfer, while the same size on a 100 megabits per second network takes 30 hours. The G-Cloud Storage Command or Storage Transfer Service are suitable for smaller datasets. For larger datasets, consider Transfer Appliance for faster offline transfer.

