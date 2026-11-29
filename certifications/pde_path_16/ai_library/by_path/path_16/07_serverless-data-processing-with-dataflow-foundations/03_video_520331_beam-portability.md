# Beam Portability

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520331` (kind: `video`, order: 3)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520331, https://www.youtube.com/watch?v=mEt-T951mUY

## [page] Beam Portability - Beam Portability | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520331
ID: `803a4819fe9550b2` | Provenance: `extracted_page`

# Beam Portability - Beam Portability | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520331

Previous

Mark as completed
Next

## [video_transcript] Video mEt-T951mUY
Source: https://www.youtube.com/watch?v=mEt-T951mUY
Time: 0.32-114.92s | https://www.youtube.com/watch?v=mEt-T951mUY&t=0s
ID: `60c383434c73b606` | Provenance: `whisper_hq`

Hi and welcome back! Now you will learn about BIM Portability. This module is made up of four sections. In this video we talk about the BIM Portability framework. To better understand the purpose of BIM Portability we can start with the vision behind it. The BIM vision is to provide a comprehensive portability framework for data processing pipelines. One that allows you to write your pipeline once in the programming language of your choice and run it with minimal effort on the execution engine of your choice with apache beam you can define your pipeline in popular languages like java python go sql with beam you also have the flexibility to move your data processing pipeline from your on-premise environment to dataflow on google cloud or any other clouds there is no vendor lock-in at the same time we believe that dataflow offers the most compelling experience across all of the runners the portability framework is a language agnostic way of representing and executing beam pipelines it introduces well-defined language neutral data structures and protocols between the sdks and the runners this interoperability layer is called portability api and enables you to use the language of your choice with the runner of your choice thus ensuring that sdks and runners can work with each other uniformly moreover because docker containerization is used you can customize the execution environment running on the worker nodes of the backend service portability brings several additional benefits let's review them together with portability every runner can work with every supported language containerization allows us a configurable hermetic worker environment. You can have multi-language pipelines and cross-language transforms because of the language agnostic representation of pipelines

## [video_transcript] Video mEt-T951mUY
Source: https://www.youtube.com/watch?v=mEt-T951mUY
Time: 114.92-132.48s | https://www.youtube.com/watch?v=mEt-T951mUY&t=114s
ID: `44560833734b2392` | Provenance: `whisper_hq`

and the isolated environment of each operation. And all of this will bring you a faster delivery of new features available in the SDKs because with portability, every time a new functionality is added to a supported language, it will automatically be available to all the orders.

