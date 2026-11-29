# BigtableIO

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607631` (kind: `video`, order: 23)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607631, https://www.youtube.com/watch?v=O-kIWT4Hzro

## [page] Sources and Sinks - BigtableIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607631
ID: `f4dbfeb5e5510e75` | Provenance: `extracted_page`

# Sources and Sinks - BigtableIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607631

Previous

Mark as completed
Next

## [video_transcript] Video O-kIWT4Hzro
Source: https://www.youtube.com/watch?v=O-kIWT4Hzro
Time: 0.08-63.26s | https://www.youtube.com/watch?v=O-kIWT4Hzro&t=0s
ID: `f223ea6fe7b2cfc7` | Provenance: `whisper_hq`

Bigtable is a scalable NoSQL database serviced by Google. Both Bigtable and Dataflow are designed for high throughput and scalability. Bigtable.io serves as the module that will communicate between Bigtable and Dataflow. You are able to include a row filter when reading from Bigtable. This allows you to filter out rows based on criteria. You can invoke this with the row filter clause and pass in the filter criteria. Another important aspect of NoSQL databases is the ability to use the index. WithKeyRange will allow you to enable a prefix scan on the index to quickly arrive at the desired prefix. There are times where you will want to continue on a pipeline after a sync write has completed. Bigtable.io has this ability by triggering the waitOn function in Beam by sending a signal to the wait function. This enables you to continue with an additional transformation after upright has completed

