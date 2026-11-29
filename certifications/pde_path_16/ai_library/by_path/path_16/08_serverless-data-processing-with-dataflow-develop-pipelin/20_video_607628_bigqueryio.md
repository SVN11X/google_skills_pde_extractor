# BigQueryIO

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607628` (kind: `video`, order: 20)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607628, https://www.youtube.com/watch?v=nZUf0slvqjs

## [page] Sources and Sinks - BigQueryIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607628
ID: `460847e590b8c776` | Provenance: `extracted_page`

# Sources and Sinks - BigQueryIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607628

Previous

Mark as completed
Next

## [video_transcript] Video nZUf0slvqjs
Source: https://www.youtube.com/watch?v=nZUf0slvqjs
Time: 0.27-129.35s | https://www.youtube.com/watch?v=nZUf0slvqjs&t=0s
ID: `b1493aa32632d703` | Provenance: `whisper_hq`

BigQuery I.O. is a useful connector for BigQuery, a scalable and serverless data warehouse. In this example, you read from BigQuery and use the standard SQL statement to retrieve results from BigQuery. When using standard SQL, Dataflow will submit the query to BigQuery and first retrieve metadata. BigQuery will then export the results to a temporary staging location in cloud storage, And then Dataflow will read the contents from there, prioritizing throughput. Once in cloud storage, you can then map the results to be used in the data pipeline. The BigQuery storage API is built to facilitate consumption from distributed processing frameworks, such as Beam. This storage API allows you to achieve very high throughput when reading from BigQuery. invoke the storage api read method use the direct read method in this example you are using the column projection feature with selected fields to reduce the number of columns accessed by BigQuery there is also a simple predicate filter that you can pass through for flow filtering by invoking the with bro restriction clause you can write to BigQuery with BigQuery io There are multiple ways to specify schema, but using the built-in schema functionality is a quick and efficient way to specify it. You will be exploring schemas in more depth later on in this course. In this Java example, you are utilizing dynamic destinations to route your writes to various tables in BigQuery. Dynamic destinations allow you to write to multiple destinations, in this case tables, with varying schemas as well. BigQuery I.O. can write to BigQuery with streams or batches. Your streaming job can write to BigQuery in batches by windowing your data and using the file loads method. By default, your streaming job will default to the streaming write method.

## [video_transcript] Video nZUf0slvqjs
Source: https://www.youtube.com/watch?v=nZUf0slvqjs
Time: 129.35-138.75s | https://www.youtube.com/watch?v=nZUf0slvqjs&t=129s
ID: `be1f1907d16061f4` | Provenance: `whisper_hq`

Here is a Python example of a BigQuery dynamic destination write. You can define the function to return the destination you would like the data routed to.

