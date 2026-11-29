# SQL Scripting and Scheduling with BigQuery

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650798` (kind: `video`, order: 30)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650798, https://www.youtube.com/watch?v=pyLvir5aR8k

## [page] The Extract, Load, and Transform Data Pipeline Pattern - SQL Scripting and Scheduling with BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650798
ID: `43691a4fdcea0c1e` | Provenance: `extracted_page`

# The Extract, Load, and Transform Data Pipeline Pattern - SQL Scripting and Scheduling with BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650798

Previous

Mark as completed
Next

## [video_transcript] Video pyLvir5aR8k
Source: https://www.youtube.com/watch?v=pyLvir5aR8k
Time: 1.84-114.7s | https://www.youtube.com/watch?v=pyLvir5aR8k&t=1s
ID: `313b9d39f08d395e` | Provenance: `whisper_hq`

With support for procedural language, BigQuery allows the execution of multiple SQL statements in sequence with shared state. This enables the automation of tasks like table creation, implementation of complex logic using constructs like if and while, and the use of transactions for data integrity. You can also declare variables and reference system variables within your procedural code. BigQuery supports user-defined functions, or UDS, for custom data transformations using SQL or JavaScript. These UDS can be persistent or temporary, and it is recommended to use SQL UDS when possible. JavaScript UDS offer the flexibility to use external libraries, and community-contributed UDS are available for reuse. Stored procedures are precompiled SQL statement collections, streamlining database operations by encapsulating complex logic for enhanced performance and maintainability. Benefits include reusability, parameterization for flexible input, and transaction handling. Stored procedures are called from applications or within SQL scripts, promoting modular design. BigQuery supports running stored procedures for Apache Spark. Apache Spark stored procedures on BigQuery can be defined in the BigQuery PySpark editor or using the create procedure statement with Python, Java, or Scala code. The code can be stored in a cloud storage file or defined inline within the BigQuery SQL editor. Remote functions extend BigQuery's capabilities by integrating with Cloud Run functions. This enables complex data transformations using Python code. You define a remote function in BigQuery, specifying the connection and endpoint to your Cloud Run function. This function can then be called directly within your SQL queries, similar to a UDF, allowing for seamless integration of custom logic.

## [video_transcript] Video pyLvir5aR8k
Source: https://www.youtube.com/watch?v=pyLvir5aR8k
Time: 114.7-197.4s | https://www.youtube.com/watch?v=pyLvir5aR8k&t=114s
ID: `22216442efb90f4f` | Provenance: `whisper_hq`

The example here shows a Python function that gets a list of signed URLs pointing to cloud storage objects and returns the length for these objects. In BigQuery, we just need to register the function. We call it object length. Then we can use it as is in SQL. Jupyter notebooks coupled with BigQuery data frames facilitate efficient data exploration and transformation. This integration emphasizes the ability to handle large data sets that exceed runtime memory, perform complex data manipulations using SQL or Python, and schedule notebook executions. The seamless integration of BigQuery data frames and popular visualization libraries further stringlines the entire process. BigQuery offers the option to save and schedule queries for repeated use. You can save queries, manage versions, and share them with others. Scheduling allows you to automate query execution by setting frequency, start and end times, and result destinations. Dataform is recommended for more complex SQL workflows. Often there are needs to perform additional tasks after a scheduled query is executed in BigQuery. These include tasks such as triggering subsequent SQL scripts, running data quality tests on the output, or configuring security measures. In an ideal situation, these actions can be automated, ensuring data pipelines remain efficient and reliable.

