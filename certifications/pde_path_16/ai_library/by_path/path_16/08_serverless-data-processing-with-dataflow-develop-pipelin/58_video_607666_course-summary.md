# Course Summary

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607666` (kind: `video`, order: 58)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607666, https://www.youtube.com/watch?v=gm8reExV_Vo

## [page] Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607666
ID: `645ad8a116da4384` | Provenance: `extracted_page`

# Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607666

Previous

Mark as completed
Next

## [video_transcript] Video gm8reExV_Vo
Source: https://www.youtube.com/watch?v=gm8reExV_Vo
Time: 0.34-114.2s | https://www.youtube.com/watch?v=gm8reExV_Vo&t=0s
ID: `5657d615f4dd847b` | Provenance: `whisper_hq`

You've reached the end of the Developing Pipelines with Dataflow course. Let's do a brief recap of what we've covered. We started by reviewing core Apache Beam concepts, defining key terms like pipelines, P-collections, P-transforms, and runners. We also covered utility transforms like par-do, grouped by key and flatten, and concluded with the breakdown of the lifecycle of a do-fun. We can put these pieces together to build basic Beam pipelines. We looked at how Windows, watermarks, and triggers work together to deal with streaming data. With the flexibility of the Beam model, you can decide how your pipeline emits results and manages late arriving data. These concepts can help you translate your business logic into a streaming pipeline that will deliver real-time insights for your applications and end users. Dataflow jobs read from sources and write to syncs. And we covered a wide range of IOs available to you through the Beam SDK, from TextIO and FileIO for text and file sets respectively to Google Cloud IOs like BigQuery, PubSub, and Bigtable. We also covered popular open source connectors like KafkaIO and Avro. These sources and syncs almost all have their own nuances. So it's important to reference the documentation to review what tuning parameters are available to you for your use case. Your organization might also need to build their own connectors for proprietary IOs. With splittable do funds, you can write your own source that leverages the utilization benefits of distributed processing to maximize throughput. Schemas help express the structure of your data in the language of Beam, making your code easier to manage and more efficient to run. State and timers provide a way for developers to manage per-key state, which gives a more fine-grained

## [video_transcript] Video gm8reExV_Vo
Source: https://www.youtube.com/watch?v=gm8reExV_Vo
Time: 114.2-226.12s | https://www.youtube.com/watch?v=gm8reExV_Vo&t=114s
ID: `f5982c0fcc4d249d` | Provenance: `whisper_hq`

control over aggregations. By manipulating the state of in-flight data and controlling when data is processed using timers, you can effectively enable any use case you can imagine, no longer limited by the limitations of Pardue and grouped by keys. We combine all of these building blocks in the Beam SDK to develop pipelines that are executed on the Dataflow service. We share a number of best practices based on years of experience working with data engineers across a wide range of use cases. Some of the highlights include implementing a dead letter queue, which can ensure that your pipeline does not stall indefinitely if it encounters corrupted input data, devising an error handling strategy for your due funds, handle JSON data using Beam's built-in JSON utility transforms, batch calls to external APIs so you don't disrupt external services, and employing various pipeline optimization techniques that are discussed in more details in the module. We explore an alternative way to launch Dataflow pipelines using SQL. Dataflow SQL provides an interface integrated into the BigQuery UI to select your sources, write a SQL statement with streaming extensions that describe your windowing logic, then write to a BigQuery table for further analysis. However, if you want to invoke Dataflow jobs via SQL programmatically, we also offer a command line interface to do just that. If you want to integrate SQL into your handcrafted Beam pipeline, you can do that with Beam SQL. We introduced Beam DataFrames, which allows you to convert a P collection to a DataFrame and interact with it using the standard methods available in the popular Pandas DataFrame API. If you are a Python developer or data scientist, this API can offer a familiar entry point into Beam

## [video_transcript] Video gm8reExV_Vo
Source: https://www.youtube.com/watch?v=gm8reExV_Vo
Time: 226.12-291.9s | https://www.youtube.com/watch?v=gm8reExV_Vo&t=226s
ID: `9eaef5a4e9ed2681` | Provenance: `whisper_hq`

In Dataflow, that looks like your existing toolkit. We finished the course by covering Beam Notebooks, which merges the Beam Python SDK with the JupyterLab interface, enabling a completely different way of authoring Beam pipelines. The interactive runner that is deployed on Beam Notebooks allow you to inspect an intermediate P collection so that you can validate your transformations before you launch your pipeline onto the Dataflow service. Beam Notebooks also contain source recording features that allow developers to prototype streaming pipelines that read from unbounded data sources. A Beam Notebook VM can be launched directly from the console UI. If you're just starting with the Python SDK, the Beam Notebook is the place to start. It comes preloaded with several tutorials and walkthroughs of the SDK, offering a learning path that is available in no other SDK. In summary, Apache Beam and Dataflow offers a compelling platform for all your data processing needs and without the fear of vendor lock-in. We're excited to see what applications you build with the concepts from this course.

