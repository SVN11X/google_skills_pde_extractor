# Lakehouse for Apache Iceberg

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650792` (kind: `video`, order: 24)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650792, https://www.youtube.com/watch?v=jhR-Vfm8rnE

## [page] The Extract and Load Data Pipeline Pattern - Lakehouse for Apache Iceberg | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650792
ID: `a8833a093d38a830` | Provenance: `extracted_page`

# The Extract and Load Data Pipeline Pattern - Lakehouse for Apache Iceberg | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650792

Previous

Mark as completed
Next

## [video_transcript] Video jhR-Vfm8rnE
Source: https://www.youtube.com/watch?v=jhR-Vfm8rnE
Time: 0.0-128.55s | https://www.youtube.com/watch?v=jhR-Vfm8rnE&t=0s
ID: `2d09e18e61dc9900` | Provenance: `whisper_hq`

BigQuery's data access capabilities extend beyond its own storage. BigQuery allows you to query data residing in sources like Cloud Storage, Google Sheets, and Bigtable using external tables. Additionally, lakehouse tables provide a way to query data across cloud storage and even other cloud object stores, expanding BigQuery's reach and flexibility for data analysis. BigQuery offers flexibility in analyzing structured data. You can load data into permanent BigQuery tables for high-performance analytics, but with data movement involved. External tables allow you to query data directly in Cloud Storage without loading it into BigQuery, which is suitable for less frequent access. Lakehouse tables provide the best of both worlds, high-performance analytics on data in Cloud Storage without the need to load it into BigQuery and without data movement. BigQuery external tables bridge the gap between Google Sheets and BigQuery, enabling direct querying of Sheets data within BigQuery. By specifying the Google Sheets URL and format, users can treat the sheet as a table in BigQuery, simplifying data analysis across platforms. However, be aware that querying external tables may have limitations, like slower performance and the unavailability of cost estimation, table preview, and query caching. Lakehouse extends BigQuery's capabilities, providing a unified interface to query data directly from your data lake and other sources without moving or copying it. Lakehouse leverages Apache Arrow for efficient data handling and offers fine-grained security and metadata caching. With Lakehouse, you can seamlessly access data across data lakes and data warehouses using familiar BigQuery tools. Lakehouse Tables provide a seamless querying experience, allowing you to interact with data stored

## [video_transcript] Video jhR-Vfm8rnE
Source: https://www.youtube.com/watch?v=jhR-Vfm8rnE
Time: 128.55-244.92s | https://www.youtube.com/watch?v=jhR-Vfm8rnE&t=128s
ID: `a4645c8b5be599b1` | Provenance: `whisper_hq`

in external sources, like cloud storage, just like you would with data in native BigQuery tables. You can use standard SQL queries to access and analyze the data within Lakehouse Tables, including select statements and joins. Behind the scenes, Lakehouse leverages metadata caching to enhance query performance, even though the data data physically resides outside BigQuery. However, some features, like query cost estimation and table preview, are not available for Lakehouse tables due to the external nature of the data. Lakehouse maintains a metadata cache. The cache stores details about external data. For example, it can contain details about Parquet files stored in Cloud Storage, such as file size, row count, and column statistics, like minimum, maximum values. This cache allows querying via BigQuery to skip listing all objects, prune files and partitions faster, and enable dynamic predicate pushdown, resulting in improved query performance. The cache allows querying by Spark to access metadata statistics that the Spark BigQuery connector can leverage to speed up queries. The metadata cache has configurable staleness, from 30 minutes to 7 days, and it can be refreshed automatically or manually. External tables in BigQuery require users to have separate permissions for both the table itself and the underlying data source. This can lead to more complex access management. Lakehouse tables offer a streamlined approach. Access is delegated through a service account, decoupling table access from the data source. This simplifies permission management and enhances security. In summary, both external and lakehouse tables enable querying data residing outside of BigQuery, but lakehouse offers broader capabilities.

## [video_transcript] Video jhR-Vfm8rnE
Source: https://www.youtube.com/watch?v=jhR-Vfm8rnE
Time: 244.92-272.06s | https://www.youtube.com/watch?v=jhR-Vfm8rnE&t=244s
ID: `a7b7674534521fd6` | Provenance: `whisper_hq`

Lakehouse supports a wider range of data formats and storage locations, including object stores across multiple cloud providers, and provides advanced security features, like column-level and row-level security. External tables are simpler to set up, but lack fine-grained security controls. Those tables offer enhanced performance, security, and flexibility for querying external data, making them suitable for enterprise data lake use cases.

