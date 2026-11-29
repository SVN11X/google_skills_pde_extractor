# Storage Solution Options on Google Cloud

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650774` (kind: `video`, order: 6)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650774, https://www.youtube.com/watch?v=LcqUkhOS9Ak

## [page] Data Engineering Tasks and Components - Storage Solution Options on Google Cloud | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650774
ID: `2f0dd28235120f01` | Provenance: `extracted_page`

# Data Engineering Tasks and Components - Storage Solution Options on Google Cloud | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650774

Previous

Mark as completed
Next

## [video_transcript] Video LcqUkhOS9Ak
Source: https://www.youtube.com/watch?v=LcqUkhOS9Ak
Time: 2.19-128.69s | https://www.youtube.com/watch?v=LcqUkhOS9Ak&t=2s
ID: `523f16031317548b` | Provenance: `whisper_hq`

There are several key products on Google Cloud that are used by data engineers. One main product is cloud storage. Unstructured data is usually well suited to be stored in cloud storage. Within cloud storage, objects are accessed by using HTTP requests, including range gets to retrieve portions of the data. The only key is the object name. There is object metadata, but the object itself is treated as unstructured bytes. The scale of the system allows for serving large static content and accepting user-uploaded content including videos, photos, and files. Objects can be up to 5 terabytes each. Cloud Storage is built for availability, durability, scalability, and consistency. It's an ideal solution for hosting static websites and storing images, videos, objects and blobs, and any unstructured data. storage has four primary storage classes standard storage near line storage cold line storage and archive storage the classes are differentiated by the expected period of object access you have a full range of cost-effective storage services for structured data to choose from when developing with Google cloud no one-size-fits-all and your choice of storage and database solutions will depend on your application and workload. Cloud SQL is Google Cloud's managed relational database service. AlloyDB is a fully managed, high-performance, post-press SQL database service from Google Cloud. Spanner is Google Cloud's fully managed relational database service that offers both strong consistency and horizontal scalability. Firestore is a fast, fully managed, serverless, no-SQL document database built for automatic scaling high performance and ease of application development big query is a fully managed serverless enterprise data warehouse for analytics big table is a

## [video_transcript] Video LcqUkhOS9Ak
Source: https://www.youtube.com/watch?v=LcqUkhOS9Ak
Time: 128.69-260.18s | https://www.youtube.com/watch?v=LcqUkhOS9Ak&t=128s
ID: `18e15aa2f9fde2e3` | Provenance: `whisper_hq`

high performance no sequel database service big table is built for fast key value lookup and supports consistent sub 10 millisecond latency the two key concepts in data engineering are that of the data lake and the data warehouse a data lake is a vast repository for storing raw unprocessed data in various formats including unstructured semi-structured and structured it serves as a centralized storage solution for diverse data types enabling flexible use cases like data science applications and business decision making a data warehouse is a structured repository designed for storing pre-processed and aggregated data from multiple sources. Primarily used for long-term business analysis, it enables efficient querying and reporting for informed decision-making. Data warehouses often operate as standalone systems, independent of other data storage solutions. BigQuery is a fully managed, serverless enterprise data warehouse for analytics. BigQuery has built-in features like machine learning, geospatial analysis, and business intelligence. BigQuery can scan terabytes in seconds and petabytes in minutes. BigQuery is a great solution for online analytical processing or OLAP workloads for big data exploration and processing. BigQuery is also well-suited for reporting with business intelligence tools. BigQuery has several easy-to-use options for accessing data. The first is via the Google Cloud Console SQL editor. The second is via the BQ command line tool, which is part of the Google Cloud SDK. The last is via a robust REST API, which supports calls in seven programming languages. BigQuery organizes data tables into units called datasets. These datasets are scoped to your Google Cloud project. When you reference a table from the command line in SQL queries or in code, you refer

## [video_transcript] Video LcqUkhOS9Ak
Source: https://www.youtube.com/watch?v=LcqUkhOS9Ak
Time: 260.18-277.98s | https://www.youtube.com/watch?v=LcqUkhOS9Ak&t=260s
ID: `8becdf144cc8322e` | Provenance: `whisper_hq`

to it by using the construct, project dataset table. Access control is through IAN and is at the dataset table, view, or column level. In order to query data in a table or view, you need at least read permissions on the table or view.

