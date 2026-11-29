# Code examples

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607637` (kind: `video`, order: 29)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607637, https://www.youtube.com/watch?v=ktI9_9qybqw

## [page] Schemas - Code examples | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607637
ID: `2706ae055d976cbf` | Provenance: `extracted_page`

# Schemas - Code examples | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607637

Previous

Mark as completed
Next

## [video_transcript] Video ktI9_9qybqw
Source: https://www.youtube.com/watch?v=ktI9_9qybqw
Time: 0.34-95.76s | https://www.youtube.com/watch?v=ktI9_9qybqw&t=0s
ID: `f0a0acff3e9f47da` | Provenance: `whisper_hq`

Let's now show some code examples. Let's show with an example how to use these more concise APIs for typical data processing examples. We'll start by filtering purchases based on geolocation using longitude and latitude coordinates. Please note that these examples only cover the Java SDK. For Python, SQL and DataFrames APIs are used instead and will be introduced later in the course. Feel free to check out the public documentation on the Apache Beam website for guidance on using schemas in Python as well. We can see how concise the code for filtering is in both cases. This is possible thanks to features introduced in Java SDK 8 to filter streams with lambdas. It's easy to understand the logic we are trying to implement with and without using schemas. Now let's see a more verbose example to implement joins in the Java SDK. Let's talk about joining datasets using this example. We're going to join transactions with purchases from an online system. It's important to point out that one transaction always has one or more purchases, so we can use an inner join. We want to calculate the total purchases per transaction, grouped by user ID. We can see how expressive the solution is when using schemas compared with actual Java without schemas. Focusing on the business logic instead of having to embed steps to cast types, schemas made your code more readable and easy to manage.

