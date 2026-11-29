# Streaming Data Processing Options

- Module: Introduction to Data Engineering on Google Cloud (`course_templates_1157`)
- Submodule: `video_650809` (kind: `video`, order: 41)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1157/video/650809, https://www.youtube.com/watch?v=rek-d-yznOE

## [page] The Extract, Transform, and Load Data Pipeline Pattern - Streaming Data Processing Options | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1157/video/650809
ID: `f985429f2ae6c6f4` | Provenance: `extracted_page`

# The Extract, Transform, and Load Data Pipeline Pattern - Streaming Data Processing Options | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1157/video/650809

Previous

Mark as completed
Next

## [video_transcript] Video rek-d-yznOE
Source: https://www.youtube.com/watch?v=rek-d-yznOE
Time: 0.5-127.4s | https://www.youtube.com/watch?v=rek-d-yznOE&t=0s
ID: `fe169e63fb7e8447` | Provenance: `whisper_hq`

Let's discuss different streaming data processing options. Batch processing involves analyzing a fixed set of stored data, suitable for tasks like payroll or billing systems. On the other hand, streaming data processing handles a continuous flow of data from various sources, making it ideal for real-time applications like fraud or intrusion detection. Streaming ETL workloads on Google Cloud involve the continuous ingestion of event data, often through PubSub. This data is often processed in real-time using Dataflow, allowing for transformations and enrichment. Finally, the processed data is loaded into various destinations, like BigQuery for analytics, enabling near real-time insights, or Bigtable for NoSQL storage. can efficiently manage high volumes of event data. PubSub acts as a central hub, receiving events like new employee or new contractor from various sources. PubSub then distributes these events to relevant systems like badge activation, facilities, and account provisioning, ensuring reliable delivery and enabling decoupled asynchronous communication between systems. Dataflow leverages the Apache Beam programming framework to efficiently process both batch and streaming data this unified approach simplifies development allowing you to use languages like java python or go dataflow seamlessly integrates with other google cloud services and offers features like a pipeline runner serverless execution templates and notebooks for a streamlined experience this code example demonstrates how to use apache beam to stream messages from pub sub transform them using a parsing function and then write the results into to BigQuery. The readFromPubSub function retrieves messages, beam.map applies the parsing transformation, and writeToBigQuery loads the transformed data

## [video_transcript] Video rek-d-yznOE
Source: https://www.youtube.com/watch?v=rek-d-yznOE
Time: 127.4-160.24s | https://www.youtube.com/watch?v=rek-d-yznOE&t=127s
ID: `1c7d9d834cfe44f5` | Provenance: `whisper_hq`

into a specified BigQuery table, creating the table if necessary and appending new data to it. Dataflow templates allow you to create reusable pipelines for recurring tasks. You can separate the pipeline design from its deployment, making it easier to manage and update. By using parameters, you can customize the pipeline for different inputs, increasing its versatility. These templated pipelines can be easily deployed through various methods, and Google provides pre-built templates for common scenarios.

