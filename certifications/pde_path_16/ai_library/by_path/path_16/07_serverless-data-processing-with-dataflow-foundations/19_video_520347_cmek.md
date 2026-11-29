# CMEK

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520347` (kind: `video`, order: 19)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520347, https://www.youtube.com/watch?v=ebLagAockpo

## [page] Security - CMEK | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520347
ID: `9f49a9e6b9c31bc5` | Provenance: `extracted_page`

# Security - CMEK | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520347

Previous

Mark as completed
Next

## [video_transcript] Video ebLagAockpo
Source: https://www.youtube.com/watch?v=ebLagAockpo
Time: 0.05-128.27s | https://www.youtube.com/watch?v=ebLagAockpo&t=0s
ID: `7139c686feab4f41` | Provenance: `whisper_hq`

The last security feature we look at is CMEK. CMEK stands for Customer Managed Encryption Key. During a Dataflow job's lifecycle, different storage locations are used to store data. When a Dataflow job is created, a cloud storage bucket is used to store binary files containing pipeline code. A cloud storage bucket is also used to temporarily store, export, or import data. While the job is running, persistent disks attached to Dataflow workers are used for persistent disk-based shuffle and streaming state storage. If a batch job is using Dataflow shuffle, the backend stores the batch pipeline state during execution. If a job is using Dataflow streaming engine, the backend stores the streaming pipeline state during execution. By default, when data is stored in any of these locations, a Google-managed key is used to encrypt the data. CMEK allows you to encrypt data at rest using one of your symmetric keys stored in Google Cloud Key Management System. This means that you can use CMEK in any of the data storage locations mentioned. When your pipeline starts and the data is loaded into the worker memory, data keys used in key-based operations, such as windowing, grouping, and joining, will be decrypted using your CMEC keys. For an additional layer of security, you can hash or transform the key. Job metadata is encrypted with Google Encryption. Job metadata includes the following. user-supplied data such as job names, job parameter values, and pipeline graphs, and system-generated data such as job IDs and IP addresses of workers. Using CMEC requires both the Dataflow service account and the controller agent service account to have the cloud KMS crypto key encryptor-decryptor role. To use CMEC, two flags need to be specified.

## [video_transcript] Video ebLagAockpo
Source: https://www.youtube.com/watch?v=ebLagAockpo
Time: 128.95-176.77s | https://www.youtube.com/watch?v=ebLagAockpo&t=128s
ID: `d0f9830f34bd1e58` | Provenance: `whisper_hq`

First, specify the cloud storage path for Dataflow to stage temporary files created during the execution of the pipeline using the temp location flag. Second, specify the location of the key in Google's key management service using the Dataflow KMS key flag. When you launch a job that uses CMEC, the region for your key and the regional endpoint for your Dataflow job must be the same. Global or multi-regional keys will not work. The bucket selected to temporarily store data must also be in the same region as the key. If you override the pipeline's worker region or zone to a different region than the region associated with your keys, regional keys will not work.

