# Eventarc

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650819` (kind: `video`, order: 51)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650819, https://www.youtube.com/watch?v=MhatTPM4xAk

## [page] Automation Techniques - Eventarc | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650819
ID: `962d140ad77191cf` | Provenance: `extracted_page`

# Automation Techniques - Eventarc | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650819

Previous

Mark as completed
Next

## [video_transcript] Video MhatTPM4xAk
Source: https://www.youtube.com/watch?v=MhatTPM4xAk
Time: 0.56-97.11s | https://www.youtube.com/watch?v=MhatTPM4xAk&t=0s
ID: `9d79ad73cf94ff45` | Provenance: `whisper_hq`

Event Arc enables the creation of a unified, event-driven architecture for loosely coupled services. Event Arc connects various event sources, including Google Cloud Services, third-party systems, and custom events via PubSub, to a range of event targets like Cloud Run functions and more. By using a standardized cloud event message format, Event Arc simplifies the integration of diverse systems and facilitates the development of responsive, scalable applications. EventArc enables deep monitoring of logging and other events which occur less frequently on Google Cloud. In the example code, EventArc is used to trigger actions in response to data insertion events in BigQuery. When an insert operation occurs in a BigQuery table, it generates a Cloud Audit Log event. EventArc can capture this event and initiate various actions, such as rebuilding a dashboard, retraining an ML model, or executing any other custom action based on the specific requirements. In summary, there are various Google Cloud data-related automation options. Cloud Scheduler and Managed Airflow are suitable for scheduled or manual triggers, while Cloud Run Functions and EventArc are event-driven. Cloud Scheduler offers low coding effort with YAML, and Managed Airflow requires medium effort with Python. Cloud Run functions support multiple languages, while Event Arc is language agnostic. As a final note, all options except Managed Airflow are serverless.

