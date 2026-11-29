# Sources & Sinks

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607626` (kind: `video`, order: 18)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607626, https://www.youtube.com/watch?v=R45FQrb2I24

## [page] Sources and Sinks - Sources & Sinks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607626
ID: `f7ae71c1de7ad6af` | Provenance: `extracted_page`

# Sources and Sinks - Sources & Sinks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607626

Previous

Mark as completed
Next

## [video_transcript] Video R45FQrb2I24
Source: https://www.youtube.com/watch?v=R45FQrb2I24
Time: 0.32-125.89s | https://www.youtube.com/watch?v=R45FQrb2I24&t=0s
ID: `d0ccff3c118dfe76` | Provenance: `whisper_hq`

Welcome to the Sources and Syncs for Dataflow module. My name is Wei Xia, and I'm a Customer Engineer for Google Cloud. In this module, you will learn about what makes Sources and Syncs in Dataflow. The module will go over some examples of Text I.O., File I.O., BigQuery I.O., PubSub I.O., Kafka I.O., Bigtable I.O., Avro I.O., and Splittable Do functions. The module will also point out some useful features associated with each I.O. In this video, we talk about sources and sinks. In a data pipeline, there's generally an input and an output. In Beam, these are called sources and sinks. A source is when you read input data into a Beam pipeline. Sources generally appear at the beginning of a pipeline, but that doesn't necessarily need to be the case, as you will see later in this module. A sink is where you would write output data from your Beam pipeline. A sink is a P-transform that performs a write to the specified destination. A P-transform is an operation that takes an input and provides an output. A common output for a sink is P-done, which signals that the branch of the pipe is done. A bounded output is a source that reads a finite amount of input. This is commonly associated with batch processing. A bounded source will be responsible for splitting up the work of reading an input into bundles. Bundles are groupings of elements in the pipeline for a unit of work. The bounded source will also provide estimates to the service and the number of bytes to be processed. Because the input is finite, there is a known start and a known end. If the bundles can be broken down into smaller chunks, Dataflow will dynamically rebalance work to achieve better performance. An unbounded source is a source that reads from an unbounded amount of input.

## [video_transcript] Video R45FQrb2I24
Source: https://www.youtube.com/watch?v=R45FQrb2I24
Time: 125.89-218.31s | https://www.youtube.com/watch?v=R45FQrb2I24&t=125s
ID: `a0866d91e8e84ed7` | Provenance: `whisper_hq`

An unbounded source is commonly associated with streaming. Checkpoints allow for the ability to bookmark where the data has been read in the source, which means that the data that has been processed in the stream doesn't need to be reread. Watermarks from sources can provide the point in time estimates for pieces of data. Finally, some unbounded sources, for example PubSubIO, have the ability to pass a record ID to allow deduplication of messages. Dataflow will keep track of the message IDs for 10 minutes and automatically discard the record if duplicated. Syncs are often p transformations that write data to an end system. You can check the code out for various syncs to see this. In general, syncs will emit a pdone value to signify the completion of the transform. There are some, such as BigtableIO, that will also allow you to continue processing data after the success, as you will see later. If you have a need for continued processing, you can also write your own P transformation sync to write out the data and have an output. Apache Beam is open source, so there are many developments contributed by the community and by Google. There are various open source IOs, and the list continues to grow. For an updated list of various IO connectors, refer to the official Apache Beam documentation page.

