# Classic templates

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614258` (kind: `video`, order: 40)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614258, https://www.youtube.com/watch?v=aCH_aKTeZds

## [page] Flex Templates - Classic templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614258
ID: `f88a6d5b91adc8e2` | Provenance: `extracted_page`

# Flex Templates - Classic templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614258

Previous

Mark as completed
Next

## [video_transcript] Video aCH_aKTeZds
Source: https://www.youtube.com/watch?v=aCH_aKTeZds
Time: 0.02-101.36s | https://www.youtube.com/watch?v=aCH_aKTeZds&t=0s
ID: `4dda1bc65ccfb3cc` | Provenance: `whisper_hq`

Hi, my name is Prathap. I'm a cloud data engineer at Google. Welcome to Dataflow Flex Templates module. In this module, we will cover review of Dataflow templates, what are Flex Templates, how to create a Flex Template, and Google provided templates. Let's start with classic templates. You might already know about Dataflow templates and why are they required, as covered in our earlier course, Serverless Data Processing with Dataflow. Let us do a quick recap. In normal cases, when a developer executes a Beam pipeline, the SDK stages all the pipeline dependencies on Google Cloud Storage and calls the Dataflow Jobs API to create a job by passing a job request object. To launch a pipeline, this workflow requires runtime dependencies to be installed, which can be challenging for non-technical users. This dependency also limits using cloud-native services like Cloud Scheduler for scheduling. Dataflow templates enables the separation of development activities and the execution activities. The initial version of templates are now referred to as classic templates. With classic templates, the developer stages the pipeline as a template file on Google Cloud Storage. Now, users can launch the pipeline referring to the template file without need for any runtime dependencies. This new approach facilitates more opportunities for automation and reusability of pipelines across the teams.

