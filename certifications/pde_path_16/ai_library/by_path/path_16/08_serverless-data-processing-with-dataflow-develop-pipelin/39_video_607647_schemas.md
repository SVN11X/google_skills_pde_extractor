# Schemas

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607647` (kind: `video`, order: 39)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607647, https://www.youtube.com/watch?v=d8ioF8rP9YY

## [page] Best Practices - Schemas | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607647
ID: `6e50c248f43958c3` | Provenance: `extracted_page`

# Best Practices - Schemas | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607647

Previous

Mark as completed
Next

## [video_transcript] Video d8ioF8rP9YY
Source: https://www.youtube.com/watch?v=d8ioF8rP9YY
Time: 0.16-139.98s | https://www.youtube.com/watch?v=d8ioF8rP9YY&t=0s
ID: `b057a84d680be9be` | Provenance: `whisper_hq`

Hi, my name is Ajay. I'm a strategic cloud engineer at Google. Till now, you have covered different building blocks of a data flow pipeline like beam basic concepts, windows, watermarks, and triggers, and their usage in creating data processing pipelines, different sources and sinks supported in data flow, beam schemas for processing structured data pipeline state and timers in this chapter we will take a deep dive into some of the best practices involved in data flow we will begin with introduction of beam schemas we will explore how using schemas we can process structured data more efficiently then we will explore best practices for handling unprocessable or erroneous records in a pipeline We will also cover some best practices around error handling and generation of POJOs, also known as plain old Java objects. We will wrap up this section with an overview of DAG optimization and ways to exploit the lifecycle of DoFER to do batch processing. Let's start by looking into beam schemas. As we have discussed in previous chapters, a schema describes a type in terms of fields and values. Each field is named and has a type. Schemas can be nested arbitrarily and can contain repeated or complex fields as well. When you use schemas in Dataflow jobs, you make your code more readable and easier to manage. Also, it allows the Dataflow service to make optimizations behind the scenes as it is aware of the type and structure of data being processed for example the data flow service optimizes the encoder and decoder required for serialization and deserialization of data as it moves from one phase to another here is an example of using schemas in java and python sdk each code snippet shows an example of a class with the name purchase and in java and python respectively it has five

## [video_transcript] Video d8ioF8rP9YY
Source: https://www.youtube.com/watch?v=d8ioF8rP9YY
Time: 139.98-145.58s | https://www.youtube.com/watch?v=d8ioF8rP9YY&t=139s
ID: `e868f35be5636d23` | Provenance: `whisper_hq`

fields, user ID, item ID, shipping address, cost sense, and transactions.

