# Cloud Storage and databases

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685698` (kind: `video`, order: 13)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685698, https://www.youtube.com/watch?v=OxXu8C9PM7M

## [page] Data storage options - Cloud Storage and databases | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685698
ID: `04e41802b9d814c0` | Provenance: `extracted_page`

# Data storage options - Cloud Storage and databases | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685698

Previous

Mark as completed
Next

## [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 0.0-118.1s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=0s
ID: `f3e48c8da5e497fb` | Provenance: `whisper_hq`

First, we look at the different managed storage services that might be useful in your applications. You have a full range of cost-effective storage services to choose from when developing with Google Cloud. No one size fits all, and your choice of storage and database solutions will depend on your application and workload. Cloud Storage is a unified object storage that lets you serve, analyze, and archive data anywhere in the world. Objects are accessed by using HTTP requests, including ranged GETs to retrieve portions of the data. The only key is the object name. There is object metadata, but the object itself is treated as unstructured bytes. The scale of the system allows for serving large static content and accepting user-uploaded content including videos, photos, and files. Objects can be up to 5 terabytes each. Cloud Storage is built for availability, durability, scalability, and consistency. It's an ideal solution for hosting static websites and storing images, videos, objects, and blobs, and any unstructured data. Firestore is a fast, fully managed, serverless, NoSQL document database built for automatic scaling, high performance, and ease of application development. Firestore provides features such as a strongly consistent storage layer, a hierarchical collection and document-based data model, real-time updates and offline features, and mobile and web client libraries. Firestore is built to scale and takes advantage of Google Cloud's powerful infrastructure with automatic scaling in response to your application's load. Firestore is an excellent choice for mobile and web apps, especially those that require flexible data storage or have external user accounts. The data model for Firestore supports flexible, hierarchical data structures.

## [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 118.1-236.34s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=118s
ID: `9eb2cab90b92f94d` | Provenance: `whisper_hq`

Store your data in documents, organized into collections. Documents can contain complex nested objects in addition to sub-collections. Bigtable is a high-performance NoSQL database service. It's a sparsely populated table that can scale to billions of rows and thousands of columns. Bigtable can store terabytes to petabytes of data. Bigtable is built for fast key-value lookup and supports consistent sub-10 millisecond latency. Due to the fast lookup and write speed of Bigtable, it's great for storing user behavior. Bigtable is ideal for operational and analytical applications and is ideal for storing large amounts of single-keyed data and performing MapReduce operations. Bigtable offers seamless scaling. Changes to the deployment configuration are immediate, so there's no downtime during reconfiguration. Bigtable supports the open-source industry standard HBase API. Cloud SQL is Google Cloud's managed relational database service. With Cloud SQL, Google manages replication, failover, and backups of your databases, so you can focus on your MySQL, PostgreSQL, or SQL Server compatible applications. Cloud SQL lets you easily configure replication and backups to protect your data. You can replicate a primary instance to one or more read replicas. A read replica is a copy of the primary that reflects changes to the primary instance in almost real time. You can enable automatic failover failover to make your database highly available. The Cloud SQL Auth Proxy works by having a local client called the proxy running in the local environment. An application communicates with the proxy by using the standard database protocol for your database. The proxy uses a secure tunnel to communicate with its companion process running on the server.

## [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 236.34-366.16s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=236s
ID: `817aadb146567314` | Provenance: `whisper_hq`

Cloud SQL Auth Proxy provides secure access to your Cloud SQL instances without you having to configure allowed IP addresses, or SSL. Cloud SQL is ideal for web frameworks, applications requiring structured data, and online transaction processing, or OLTP, workloads. It is ideal for applications using MySQL, PostgreSQL, or SQL Server, with minimal refactoring required for migration to Google Cloud. LOADB is a fully managed, high performance PostgreSQL database service from Google Cloud. It combines the best of Google with PostgreSQL. Historically, a PostgreSQL database runs on a single VM with an attached disk. Scaling this type of architecture is difficult. With AlloyDB, Google separates the compute and storage for the database. Google databases like Bigtable and Spanner have traditionally used the same approach, allowing them to scale extremely well. AlloyDB gains the same benefits, allowing the database to scale while maintaining high performance for both reads and writes. AlloyDB is four times faster than standard PostgreSQL for transactional workloads. The columnar engine of AlloyDB results in a hundred times faster performance than standard PostgreSQL for analytical queries with zero impact on performance when running business intelligence reporting and hybrid transactional and analytical processing workloads. AlloyDB has full PostgreSQL compatibility and high availability with automatic scaling. Google manages replication, failover, and backups of your databases, so you can focus on your applications. The AlloyDB auth proxy, which is similar to the Cloud SQL auth proxy, provides secure access to the database without having to configure allowed IP addresses or SSL certificates. LADB is ideal for applications requiring high performance and PostgreSQL compatibility.

## [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 366.16-415.22s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=366s
ID: `e374854d5d5bade7` | Provenance: `whisper_hq`

The predictable and high performance is perfect for applications that want to perform a mix of transactional and analytical processing. Spanner is Google Cloud's fully managed relational database service that offers both strong consistency and horizontal scalability. It's designed for mission-critical online Transactional Processing, or OLTP, applications. Spanner provides automatic, synchronous replication for high availability. Spanner is built for multi-region replication and offers one of the highest SLAs in the industry, 99.999%. Spanner is ideal for applications with relational, structured, and semi-structured data that require high availability, strong consistency, and transactional reads and writes.

