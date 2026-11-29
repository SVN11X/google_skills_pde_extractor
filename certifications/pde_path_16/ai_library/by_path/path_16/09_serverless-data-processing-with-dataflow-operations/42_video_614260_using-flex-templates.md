# Using flex templates

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614260` (kind: `video`, order: 42)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614260, https://www.youtube.com/watch?v=Qko94OJcEgU

## [page] Flex Templates - Using flex templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614260
ID: `7196805b6c18d930` | Provenance: `extracted_page`

# Flex Templates - Using flex templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614260

Previous

Mark as completed
Next

## [video_transcript] Video Qko94OJcEgU
Source: https://www.youtube.com/watch?v=Qko94OJcEgU
Time: 0.5-116.86s | https://www.youtube.com/watch?v=Qko94OJcEgU&t=0s
ID: `97e3fd701f891c47` | Provenance: `whisper_hq`

Now, let us check out how to create a FlexTemplate and run the Dataflow job from a FlexTemplate. Turning a Dataflow pipeline into a FlexTemplate is easy and straightforward. First, create a metadata file indicating the pipeline parameters. Next, run the FlexTemplate build gcloud command. Let us cover these steps in detail. Create a metadata.json file with details like the pipeline name, description, and parameter details. You can also specify regexes for any parameters that need to be validated against user-supplied values before the template is launched. This fail-fast approach avoids the overhead of launching a job that may potentially fail due to incorrect parameter values. The gcloud-dataflow-flex-template-build command can be used to build a flex template. In this command, you will provide the paths to store the Docker image and template specification file. Refer to the metadata file created in previous step, specify the artifact details such as .jar file in this example and entry point for execution. Executing this command will package the pipeline artifacts into a Docker image, pushes the image into Google container registry, create a template spec file on cloud storage containing the image URL and parameter details. For detailed instructions, check out our public documentation. Flex templates can be launched through several channels like Google Cloud Console, G Cloud, Rust API, or Cloud Scheduler. To launch a flex template from the Google Cloud Console, select the custom template from dataflow template dropdown, enter the cloud storage path referring to a template specification file, provide the pipeline options, and run the job. To launch a Flex Template from gcloud, use the flex-template run command by referring

## [video_transcript] Video Qko94OJcEgU
Source: https://www.youtube.com/watch?v=Qko94OJcEgU
Time: 116.86-156.14s | https://www.youtube.com/watch?v=Qko94OJcEgU&t=116s
ID: `304583a8e1f97368` | Provenance: `whisper_hq`

to the template specification file and passing the template parameters as required by the pipeline. Alternatively, you can also run the template with a REST API request. Remember that classic templates and flex templates use different endpoints. Flex templates can also be scheduled using the native cloud scheduler. In this example, the template has been scheduled to run every 30 minutes. This table provides the detailed comparison of classic and flex templates. Google recommends using flex templates for any data flow pipeline that you would like years

