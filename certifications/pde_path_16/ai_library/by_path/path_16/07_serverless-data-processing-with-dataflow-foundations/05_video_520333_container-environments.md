# Container Environments

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520333` (kind: `video`, order: 5)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520333, https://www.youtube.com/watch?v=oazNZHmB6_Y

## [page] Beam Portability - Container Environments | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520333
ID: `7168826ade5aa5ce` | Provenance: `extracted_page`

# Beam Portability - Container Environments | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520333

Previous

Mark as completed
Next

## [video_transcript] Video oazNZHmB6_Y
Source: https://www.youtube.com/watch?v=oazNZHmB6_Y
Time: 0.32-89.72s | https://www.youtube.com/watch?v=oazNZHmB6_Y&t=0s
ID: `d80055d2b1af9bc6` | Provenance: `whisper_hq`

In this video we'll look at container environments. The Beam SDK runtime environment can be containerized with Docker to isolate it from other runtime systems. Each user operation has an associated environment in which to execute. Typically, supported SDKs provide a default environment that you can further customize. Because of containerization you can benefit from ahead-of-time installation, you can include arbitrary dependencies and even further customization is possible now let's see how you can run your pipeline with custom containers to use this feature you need to have the apache beam sdk version 2.25.0 or later installed if you want to test your pipeline locally you also need to have docker installed to create a custom container image create a docker file in which you specify the apache beam image as the parent image then add your own customizations after creating your custom docker file you need to build the image and push it to a container registry to do so you need to specify your project the name of the image repository the tag that you want to associate with your image and the image registry host name then you can use either cloud or Docker to build the image and push it to a container registry like gcr.io. Finally, you can launch your Dataflow job by referencing the regular parameters and the location of the custom container image.

