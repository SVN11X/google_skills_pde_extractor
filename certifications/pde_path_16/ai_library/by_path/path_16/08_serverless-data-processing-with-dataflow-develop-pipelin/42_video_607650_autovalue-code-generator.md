# AutoValue code generator

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607650` (kind: `video`, order: 42)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607650, https://www.youtube.com/watch?v=hY-jRTjX2jA

## [page] Best Practices - AutoValue code generator | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607650
ID: `6bb82506b6764fad` | Provenance: `extracted_page`

# Best Practices - AutoValue code generator | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607650

Previous

Mark as completed
Next

## [video_transcript] Video hY-jRTjX2jA
Source: https://www.youtube.com/watch?v=hY-jRTjX2jA
Time: 0.0-108.74s | https://www.youtube.com/watch?v=hY-jRTjX2jA&t=0s
ID: `afbf35de725f6e34` | Provenance: `whisper_hq`

In this section, we will explore some of the utility classes that the Beam SDK provides for generating POJOs, which stands for Plain Old Java Object. Overall, Apache Beam Schemas are the best way to represent objects in a pipeline because of the intuitive way they allow you to work with structured data. However, there are still places where a POJO is needed. While developing pipelines in Java, for example, when dealing with key value objects or handling the object state. Hand-building POJOs require you to code appropriate overrides for the equal and hash code methods, which can be time-consuming and error-prone. You can end up with inconsistent applications easily. To avoid this, use the AutoValue class builder to generate POJOs. This ensures that the necessary overrides are covered and lets you avoid the potential errors introduced by hand coding. AutoValue is heavily used within the Apache Beam codebase, so familiarity with it is useful if you want to develop Apache Beam pipelines on Dataflow using Java SDK. AutoValue can also be used in concert with Apache Beam schemas if you add on default schemas annotation for more information see creating schemas in reference section in the end for more information on auto value see auto value docs in the reference section remember this is only applicable to java based pipelines

