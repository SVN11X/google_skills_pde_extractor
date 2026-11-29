# Beam schemas

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607636` (kind: `video`, order: 28)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607636, https://www.youtube.com/watch?v=pdvO6pn6_y4

## [page] Schemas - Beam schemas | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607636
ID: `d2d3ca7842f623b3` | Provenance: `extracted_page`

# Schemas - Beam schemas | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607636

Previous

Mark as completed
Next

## [video_transcript] Video pdvO6pn6_y4
Source: https://www.youtube.com/watch?v=pdvO6pn6_y4
Time: 0.02-136.12s | https://www.youtube.com/watch?v=pdvO6pn6_y4&t=0s
ID: `531e4ec2539213ab` | Provenance: `whisper_hq`

Hi there, my name is David Sabatatinter and I work as outbound product manager for data analytics at Google Cloud. In this module, I'm going to introduce BIM schemas and also provide some code examples. This module about schemas is part of the Dataflow Developing Pipelines course. Let's start introducing schemas before we look at some examples. A P collection must consist of elements of the same type. For example, it could consist of many JSON objects. or of other available object types like byte-string, also known as plaintext, afro, or protocol-buffer. To BIM, these collections of types are blobs that are passed between transforms. However, to support distributed processing, BIM needs to be able to encode each individual element, for example, as a byte-string, so elements can be read and passed around to distributed workers. Common beam sources can produce JSON, afro, protobuf, or database raw objects. All of these types have well-defined structures, structures that can often be determined by examining the type. Even within an SDK pipeline, simple Java POJOs, or equivalent structures in other languages, are often used as intermediate types. These also have a clear structure that you can infer by applying a custom coder and inspecting the class. As we have seen in our previous slide, the types of records being processed typically have an obvious structure. By understanding the structure of a pipeline's records, we can provide much more concise APIs for data processing. And actually, database folks have known this since the 70s using schemas. Schemas to the rescue. Most structured records share some common characteristics, which can be represented as schemas. They can be subdivided into separate name fields and values. Fields usually have string names, but sometimes,

## [video_transcript] Video pdvO6pn6_y4
Source: https://www.youtube.com/watch?v=pdvO6pn6_y4
Time: 136.12-216.74s | https://www.youtube.com/watch?v=pdvO6pn6_y4&t=136s
ID: `b8020eb07e3a6051` | Provenance: `whisper_hq`

as in the case of indexed tuples, have numerical indices instead. There is a finite list of primitive types that a field can have. These often match primitive types in most programming languages, int, long, string, and so on. Often, a field type can be marked as optional, sometimes referred to as nullable or required. Often, records have a nested structure. A nested structure occurs when a field itself has subfields, so the type of the field itself has a schema. These structure records have some commonly feature array or map type fields. Now, in order to take advantage of schemas, your P collection must have a schema attached to it. Often, the source itself will attach a schema to the P collection. For example, when using Avro.io to read Avro files, the source can automatically infer a Beam schema from the Avro schema and attach that to the Beam P collection. However, not all sources produce schemas. In addition, Beam pipelines often have intermediate stages and types, and those also can benefit from the expressiveness of schemas.

