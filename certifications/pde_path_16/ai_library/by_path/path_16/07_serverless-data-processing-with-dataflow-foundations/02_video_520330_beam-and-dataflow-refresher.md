# Beam and Dataflow Refresher

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520330` (kind: `video`, order: 2)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520330, https://www.youtube.com/watch?v=7k3NJfGXpoE

## [page] Introduction - Beam and Dataflow Refresher | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520330
ID: `e133e6a443714ae8` | Provenance: `extracted_page`

# Introduction - Beam and Dataflow Refresher | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520330

Previous

Mark as completed
Next

## [video_transcript] Video 7k3NJfGXpoE
Source: https://www.youtube.com/watch?v=7k3NJfGXpoE
Time: 0.16-91.44s | https://www.youtube.com/watch?v=7k3NJfGXpoE&t=0s
ID: `80d99de2f8fd38c4` | Provenance: `whisper_hq`

Hi, I'm Federico Patota, a cloud consultant here at Google. In this section, we will revisit some concepts on the relationship between Apache Beam and Dataflow, and we will see why customers value Dataflow so much. Apache Beam is an open-source unified programming model to define both batch and streaming processing pipelines. To create a pipeline, you can use the Beam SDK of the language of your choice to build a program that defines your data processing pipeline. BIM SDKs use the same classes to represent both batch and streaming data sources, and the same transforms to operate on that data. We will talk more about this in the next course on developing pipelines. A pipeline can be run locally on your computer, remotely on a virtual machine in a data center, or by using the services of a cloud provider. To decide which will be the engine powering your pipeline, you need to specify a runner. Each runner has its own configuration and it is associated with a backend service. As you might know already, Dataflow is one of the runners available in Apache Beam. It is a fully managed data processing service with automated provisioning and management of processing resources. Dataflow includes resource autoscaling and dynamic work rebalancing to maximize resource usage and automatically optimize your pipeline execution. It is part of the Google Cloud ecosystem and uses horizontal services like logging and monitoring. Dataflow allows you to separate compute and storage resources. We will cover this more in detail in another module of this course.

