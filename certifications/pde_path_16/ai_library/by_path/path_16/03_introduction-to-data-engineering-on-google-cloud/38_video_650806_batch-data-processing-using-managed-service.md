# Batch Data Processing Using Managed Service for Apache Spark

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650806` (kind: `video`, order: 38)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650806, https://www.youtube.com/watch?v=beCKFkK5dzI

## [page] The Extract, Transform, and Load Data Pipeline Pattern - Batch Data Processing Using Managed Service for Apache Spark | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650806
ID: `af64afeb10b8440c` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Batch Data Processing Using Managed Service for Apache Spark | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650806

Previous

Mark as completed
Next

## [video_transcript] Video beCKFkK5dzI
Source: https://www.youtube.com/watch?v=beCKFkK5dzI
Time: 0.4-116.62s | https://www.youtube.com/watch?v=beCKFkK5dzI&t=0s
ID: `a4d4c66d56bd44e2` | Provenance: `whisper_hq`

Managed service for Apache Spark allows you to seamlessly run your Apache Hadoop and Spark workloads on Google Cloud. You can leverage HDFS data stored on cloud storage and use managed service for Apache Spark to perform transformations with Spark jobs. The results can then be easily stored in various destinations like cloud storage, BigQuery, or NoSQL databases like Bigtable, all within the Google Cloud ecosystem. Managed Service for Apache Spark is Google Cloud's managed service for data processing using Hadoop and Spark. It offers flexibility with runtimes on Compute Engine, GKE, and Serverless Spark, and provides a rich open-source ecosystem. Managed Service for Apache Spark simplifies cluster management with workflow templates, autoscaling, and the option for both permanent and ephemeral clusters. It also integrates seamlessly with other Google Cloud Storage services, eliminating the need for disk-based HDFS. Managed service for Apache Spark clusters on Compute Engine offer flexible storage options. Clusters can utilize HDFS on persistent disks for cluster storage or leverage other Google Cloud Storage services, like Cloud Storage for persistent data. Additionally, managed service for Apache Spark integrates with BigQuery and Bigtable using connectors, enabling seamless interaction with these data stores. This setup allows users to choose the most suitable storage solution for their specific needs while taking advantage of Managed Service for Apache Spark's processing capabilities. Managed Service for Apache Spark workflow templates allow you to define and manage complex data processing workflows with dependencies between jobs. You can specify these workflows in a YAML file, providing details about the jobs like Hadoop or Spark,

## [video_transcript] Video beCKFkK5dzI
Source: https://www.youtube.com/watch?v=beCKFkK5dzI
Time: 116.62-235.47s | https://www.youtube.com/watch?v=beCKFkK5dzI&t=116s
ID: `619fa8768fa7af5c` | Provenance: `whisper_hq`

their order of execution, and any required parameters. These templates can then be submitted to Google Cloud using the gcloud command line tool, where they will be executed on either a managed ephemeral cluster or an existing predefined cluster. Apache Spark is a versatile framework for data processing, offering various capabilities through its components like Spark SQL for structured data, Spark Streaming for real-time data, MLlib for machine learning, and GraphX for graph processing. Spark supports multiple languages, including R, SQL, Python, Scala, and Java, making it accessible to a wide range of users. With these features, Spark excels in tasks like data engineering, machine learning, analytics, and many more. Managed service for Apache Spark Serverless simplifies Spark workload execution by eliminating cluster management. It offers automatic scaling, cost efficiency with pay-per-execution pricing, faster deployment, and no resource contention. Users can focus solely on writing and executing their code, making it ideal for various Spark use cases, like batch processing, interactive notebooks, and Gemini Enterprise Agent Platform pipelines. Managed service for Apache Spark Serverless offers two main execution modes, serverless for batches and serverless for interactive notebook sessions. Batches are submitted using the gcloud command line tool and are ideal for automated or scheduled jobs. Interactive sessions leverage JupyterLab, either locally or within the Google Cloud environment, for interactive development and exploration. The platform also supports features like BigQuery external procedures, templates, custom containers, and a pay-as-you-go pricing model. Managed service for Apache Spark serverless

## [video_transcript] Video beCKFkK5dzI
Source: https://www.youtube.com/watch?v=beCKFkK5dzI
Time: 235.47-296.57s | https://www.youtube.com/watch?v=beCKFkK5dzI&t=235s
ID: `93fb24922fe322ef` | Provenance: `whisper_hq`

It seamlessly integrates with various Google Cloud services, enhancing its functionality and usability. It leverages managed service for Apache Spark History Server and Dataproc Metastore for persistent storage and metadata management. It interacts with BigQuery for data warehousing and analytics, and with Gemini Enterprise Agent Platform Workbench for machine learning tasks. Additionally, it utilizes cloud storage and other storage services for data storage and retrieval. Behind the scenes, it creates and manages ephemeral clusters for efficient job execution. The lifecycle of an interactive notebook session begins with its creation, where various configurations like runtime version and network settings are defined. Once active, the session allows for code development and execution, with the kernel transitioning between idle and busy states. The session eventually reaches a shutdown phase, either manually triggered or due to inactivity, leading to the kernel being shut down and its state becoming unknown.

