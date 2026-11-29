# Lab intro: Building Event-Driven Orchestration on Google Cloud

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `video_652673` (kind: `video`, order: 20)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/465/video/652673, https://www.youtube.com/watch?v=DXjMtaAzX6k

## [page] Choreography and Orchestration - Lab intro: Building Event-Driven Orchestration on Google Cloud | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652673
ID: `484b70b7f9782e66` | Provenance: `extracted_page`

# Choreography and Orchestration - Lab intro: Building Event-Driven Orchestration on Google Cloud | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652673

Previous

Mark as completed
Next

## [video_transcript] Video DXjMtaAzX6k
Source: https://www.youtube.com/watch?v=DXjMtaAzX6k
Time: 0.28-80.16s | https://www.youtube.com/watch?v=DXjMtaAzX6k&t=0s
ID: `80806056d03f4b98` | Provenance: `whisper_hq`

Workflows, EventArc, Cloud Tasks, and Cloud Scheduler provide a powerful set of features that can be used to create exciting applications when using a microservices architecture. In this lab, you use these four services to implement a series of steps that occur when an image is added to a cloud storage bucket. You create an EventArc trigger that detects when an image file is uploaded to a cloud storage bucket. The trigger starts a workflow to analyze the image and create a thumbnail. Another EventArc trigger will run a delete image service in Cloud Run when an image file is deleted from the bucket. You create a workflow that receives the file creation event from EventArc. This workflow calls the Cloud Vision API to analyze the photo, and then the workflow extracts metadata from the Cloud Vision response. If the image content is safe, the image metadata is stored in Firestore, and a cloud task is queued to create an image thumbnail. The Cloud Task starts a Cloud Run service that creates a thumbnail of the uploaded image. Finally, Cloud Scheduler starts a Cloud Run service every minute to create a collage of the latest image thumbnails. This lab shows how easy it is to build compelling applications in Google Cloud using Event Arc, Workflows, Cloud Tasks, and Cloud Scheduler.

