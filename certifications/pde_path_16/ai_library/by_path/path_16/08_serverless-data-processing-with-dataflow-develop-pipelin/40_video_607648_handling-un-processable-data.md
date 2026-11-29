# Handling un-processable data

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607648` (kind: `video`, order: 40)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607648, https://www.youtube.com/watch?v=QDkfWSaLXts

## [page] Best Practices - Handling un-processable data | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607648
ID: `793b2f9caf6d2a9c` | Provenance: `extracted_page`

# Best Practices - Handling un-processable data | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607648

Previous

Mark as completed
Next

## [video_transcript] Video QDkfWSaLXts
Source: https://www.youtube.com/watch?v=QDkfWSaLXts
Time: 0.16-81.44s | https://www.youtube.com/watch?v=QDkfWSaLXts&t=0s
ID: `819c3b4e3f60dfa2` | Provenance: `whisper_hq`

next section is handling unprocessable or erroneous records in a pipeline when working in a real world use case we should design our pipelines to handle data that is not in the desired or expected format erroneous records may cause our pipeline to fail if not handled properly when faced with erroneous records rather than just log the issue send the raw data into a persistent storage medium such as BigQuery or cloud storage to handle them separately. use tuple tags to access multiple outputs from the resulting p collection. Here we can see the pseudo code to implement the dead letter sync pattern. Consider wrapping user code inside a process element function with a try-catch block. Inside the try-catch block, avoid logging every error exception as it may overwhelm the whole pipeline especially when the percentage of errors increases instead send the erroneous records to an alternative dead letter sync line 11 in this snippet shows the erroneous records is being sent to a side output using dead letter tag finally it is written to a different sync at line 15.

