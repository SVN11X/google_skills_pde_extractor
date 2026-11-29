# Cross-Language Transforms

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520334` (kind: `video`, order: 6)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520334, https://www.youtube.com/watch?v=yZw9gVpCm6g

## [page] Beam Portability - Cross-Language Transforms | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520334
ID: `eada02827645d008` | Provenance: `extracted_page`

# Beam Portability - Cross-Language Transforms | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520334

Previous

Mark as completed
Next

## [video_transcript] Video yZw9gVpCm6g
Source: https://www.youtube.com/watch?v=yZw9gVpCm6g
Time: 0.37-84.23s | https://www.youtube.com/watch?v=yZw9gVpCm6g&t=0s
ID: `d1fe21521c90db47` | Provenance: `whisper_hq`

In this video we look at cross-language transforms. With the language-agnostic representation of pipelines and the possibility to specify the environment of each operation, you are no longer limited to a single language in a given pipeline. Portability makes it possible for you to run multi-language pipelines that leverage the respective benefits of the individual SDKs. For example, you can now write a Python pipeline while using IEO connectors that were are only available in Java. Or if you want to use a TensorFlow extended block of code for a machine learning model in your Java pipeline, you can now use a cross-language transform. Let's go through an example together. The code you see represents a part of a Python streaming pipeline. The read from Kafka transform imported from the Apache Beam IO Kafka module is a cross-language transform implemented using the Beam Java SDK. Under the hood, to make Java transforms available to a Dataflow Python pipeline, the Apache Beam Python SDK starts up a local Java service on your computer to create and inject the appropriate Java pipeline fragments into your Python pipeline. Then, the SDK downloads and stages the necessary Java dependencies needed to execute these transforms. And at runtime, the Dataflow workers will execute the Python and Java code simultaneously to run your pipeline.

