# Cloud Run Functions

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650818` (kind: `video`, order: 50)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650818, https://www.youtube.com/watch?v=UdtAa7t--n0

## [page] Automation Techniques - Cloud Run Functions | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650818
ID: `24947c59be73b935` | Provenance: `extracted_page`

# Automation Techniques - Cloud Run Functions | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650818

Previous

Mark as completed
Next

## [video_transcript] Video UdtAa7t--n0
Source: https://www.youtube.com/watch?v=UdtAa7t--n0
Time: 0.59-61.03s | https://www.youtube.com/watch?v=UdtAa7t--n0&t=0s
ID: `6fa9193805b1dad7` | Provenance: `whisper_hq`

Cloud Run functions allow you to execute code in response to various Google Cloud events. These events can originate from sources like HTTP requests, PubSub messages, cloud storage changes, Firestore updates, or custom events through EventArc. When triggered, a Cloud Run function provides a serverless execution environment where your code runs, supporting multiple programming languages for flexibility. Cloud Run functions easily automate routine tasks on Google Cloud. In the example code, a managed service for Apache Spark workflow template is triggered after a file is uploaded to Cloud Storage. A Cloud Run function is used to capture the Cloud Storage new file event and call the Dataproc API. The Dataproc API then executes the specified workflow template, using the uploaded file as an input parameter. parameter. The final result of the workflow execution is stored in cloud storage.

