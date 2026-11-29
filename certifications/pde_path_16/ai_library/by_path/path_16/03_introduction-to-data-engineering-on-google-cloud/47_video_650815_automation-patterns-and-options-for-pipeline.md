# Automation Patterns and Options for Pipelines

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650815` (kind: `video`, order: 47)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650815, https://www.youtube.com/watch?v=wt45ciEnOQo

## [page] Automation Techniques - Automation Patterns and Options for Pipelines | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650815
ID: `4119be37daadeca2` | Provenance: `extracted_page`

# Automation Techniques - Automation Patterns and Options for Pipelines | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650815

Previous

Mark as completed
Next

## [video_transcript] Video wt45ciEnOQo
Source: https://www.youtube.com/watch?v=wt45ciEnOQo
Time: 0.36-58.32s | https://www.youtube.com/watch?v=wt45ciEnOQo&t=0s
ID: `0440e15dd126ba0a` | Provenance: `whisper_hq`

Let's start with automation patterns and options for pipelines. On Google Cloud, ELT and ETL workloads can be automated for recurring execution. For example, in a scheduled ELT, a defined schedule triggers data extraction from BigQuery, transformation via dataform, and loading back into BigQuery. Meanwhile, in the example shown for an event-driven ETL, a file upload to cloud storage initiates batch process using managed service for Apache Spark, culminating in data landing in cloud storage. Google Cloud offers a suite of services to automate and orchestrate your workloads. For scheduled tasks or one-off jobs, you can leverage Cloud Scheduler and Managed Airflow. If your workflows require orchestration, Managed Airflow is the ideal choice. To trigger actions based on events, consider using Cloud Run Functions or EventArc.

