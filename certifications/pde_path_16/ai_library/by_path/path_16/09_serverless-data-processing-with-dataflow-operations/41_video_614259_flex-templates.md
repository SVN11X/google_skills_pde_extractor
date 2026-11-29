# Flex templates

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614259` (kind: `video`, order: 41)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614259, https://www.youtube.com/watch?v=DInHnQ17-x4

## [page] Flex Templates - Flex templates | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614259
ID: `b34dd887d6e1326b` | Provenance: `extracted_page`

# Flex Templates - Flex templates | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614259

Previous

Mark as completed
Next

## [video_transcript] Video DInHnQ17-x4
Source: https://www.youtube.com/watch?v=DInHnQ17-x4
Time: 0.11-121.47s | https://www.youtube.com/watch?v=DInHnQ17-x4&t=0s
ID: `2fc7e05e83362e83` | Provenance: `whisper_hq`

Classic templates have couple of challenges, value provider support for Beam IOTransforms and lack of support for dynamic DAC. Let us check each of them in detail. Pipeline options or compile time parameters. To make these options available to users while launching templates, pipeline options have to be converted to runtime parameters. The value provider interface allows the templates to accept runtime parameter values provided by end users. Value provided interface support has been added for several Google and non-Google IOs. But there are few open source IOs that lack value provided support, which means that pipelines developed using these IOs cannot be converted to classic templates. In classic templates, the pipeline graph gets built when the developer converts the pipeline into a template. Due to this, the shape of the graph cannot be changed based on user-provided options. An example would be if you developed a pipeline that consumes events from PubServe and would like to load these events either to BigQuery or Cloud Storage, depending on the user's choice at runtime. With classic templates, since the dynamic selection of sync node at template launch time is not possible, you need to create two separate variations of this template, one for writing to BigQuery and the other for Cloud Storage. To address these challenges, Google has built the next generation of templates referred to as Flex Templates. With Flex Templates, the pipeline developer packages the pipeline artifacts into Docker image and stages the image on Google Container Registry. In addition, the developer creates a metadata specification file on Cloud Storage. Users can launch a template referring to a metadata spec file stored on cloud storage by passing appropriate parameter values.

## [video_transcript] Video DInHnQ17-x4
Source: https://www.youtube.com/watch?v=DInHnQ17-x4
Time: 121.47-148.25s | https://www.youtube.com/watch?v=DInHnQ17-x4&t=121s
ID: `4f2058972c60adc4` | Provenance: `whisper_hq`

Behind the scenes, the template launcher service reads the metadata spec file, downloads the Docker image, and invokes the pipeline using user-supplied values. It's important to note that with Flex Templates, the job graph is generated when the end user launches the templates, whereas with classic templates, the graph is generated when the templates are created. This distinction makes flex templates more flexible than classic templates.

