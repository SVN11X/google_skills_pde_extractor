# Windowing in SQL

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607659` (kind: `video`, order: 51)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607659, https://www.youtube.com/watch?v=UbdLI59r_CA

## [page] Dataflow SQL and DataFrames - Windowing in SQL | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607659
ID: `09a035dde0245c83` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Windowing in SQL | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607659

Previous

Mark as completed
Next

## [video_transcript] Video UbdLI59r_CA
Source: https://www.youtube.com/watch?v=UbdLI59r_CA
Time: 0.32-52.72s | https://www.youtube.com/watch?v=UbdLI59r_CA&t=0s
ID: `5e499c39f387ba6b` | Provenance: `whisper_hq`

Let's move now to see how we can apply streaming concepts like windowing in SQL. We're going to see how we can implement the different types of windows for our aggregations as we stream data. The first one you will remember from previous sections is the tumbling or fixed window. We can see in this query how the tumbled term is included to incorporate that type of windowing. Then for hopping or sliding windows, the same approach can be done using the hop term. in this case, including two different intervals, one defining the length of the window and the other when the new window begins. Lastly, we can see how session windows will be implemented in SQL. In this case, session will be used, including the interval of time that determines when a new session window must be created.

