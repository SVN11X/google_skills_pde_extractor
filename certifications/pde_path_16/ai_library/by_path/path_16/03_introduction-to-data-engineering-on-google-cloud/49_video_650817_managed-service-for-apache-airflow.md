# Managed Service for Apache Airflow

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650817` (kind: `video`, order: 49)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650817, https://www.youtube.com/watch?v=-dW72nXOXMs

## [page] Automation Techniques - Managed Service for Apache Airflow | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650817
ID: `01714e036e4f95cc` | Provenance: `extracted_page`

# Automation Techniques - Managed Service for Apache Airflow | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650817

Previous

Mark as completed
Next

## [video_transcript] Video -dW72nXOXMs
Source: https://www.youtube.com/watch?v=-dW72nXOXMs
Time: 0.9-93.41s | https://www.youtube.com/watch?v=-dW72nXOXMs&t=0s
ID: `ac1923eed40f8e64` | Provenance: `whisper_hq`

Managed Airflow acts as a central orchestrator, seamlessly integrating your pipelines across diverse systems, whether on Google Cloud, on-premises, or even multi-cloud environments. Managed Airflow leverages Apache Airflow, incorporating essential elements like operators, tasks, and dependencies to define and manage your workflows. Additionally, Managed Airflow offers robust features for triggering, monitoring, and logging, ensuring comprehensive control over your pipeline executions. Developing and executing workflows using Apache Airflow and Managed Airflow is easily done using Python. First, you leverage Apache Airflow operators to craft your directed acyclic graph, or DAG, defining the tasks and their dependencies. Next, the DAG is deployed to Managed Airflow, which handles the parsing and scheduling of your workflow. Managed Airflow further manages the execution of your tasks, incorporating features like error handling, retries, and monitoring to ensure smooth operation. With minimal effort, Managed Airflow can be used to run a data analytics DAG. In the example code, the workflow retrieves a file from cloud storage, loads it into BigQuery, and then performs a join operation with an existing BigQuery table. table. The joined results are then inserted into a new BigQuery table. Finally, Manage Service for Apache Spark is used for further data transformation.

