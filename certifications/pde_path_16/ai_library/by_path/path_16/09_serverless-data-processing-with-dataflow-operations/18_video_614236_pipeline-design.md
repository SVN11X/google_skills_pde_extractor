# Pipeline Design

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614236` (kind: `video`, order: 18)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614236, https://www.youtube.com/watch?v=4bV0pNalCB0

## [page] Performance - Pipeline Design | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614236
ID: `c6df94c67fd1baab` | Provenance: `extracted_page`

# Performance - Pipeline Design | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614236

Previous

Mark as completed
Next

## [video_transcript] Video 4bV0pNalCB0
Source: https://www.youtube.com/watch?v=4bV0pNalCB0
Time: 0.82-138.3s | https://www.youtube.com/watch?v=4bV0pNalCB0&t=0s
ID: `5b2221de0af04885` | Provenance: `whisper_hq`

Hi, I'm Ajay. I'm a strategic cloud engineer at Google. In this module, we'll discuss performance considerations we should be aware of while developing batch and streaming pipelines in Dataflow. We will begin with some general pipeline design considerations. Then we will discuss effects of data shape on performance of a pipeline. Next, we'll see impact of external systems on a Dataflow pipeline. In the end, we'll wrap up this section with insights of dataflow-specific performance optimization options. Let's begin with Overview of Pipeline Design Decisions Which Impacts Performance of a Pipeline. We might sometimes underestimate simple considerations that are critical to a pipeline's performance. Filtering data early might be considered one such option. it is recommended to place transformations that reduce the volume of data as high up on the graph as possible this includes placing them above window operations even though the window transformation itself does nothing more than tag element in preparation for the next aggregation step in the dag choose coders that provide good performance for example in the java sdk do not use serializable coder choose a more efficient coder for example protocoder or schemas protip encoding and decoding are a large source of overhead in a pipeline thus if you have large block but only need to read part of it you could selectively decode just that part for example using protobufs field mask type may be an option to just do that So instead of parsing full blob to proto and then extracting a key to groupby, you could just read the key. If your pipeline has large window aggregating large volume of data, you can create window plus combine before the main sliding window to reduce the volume of elements to be processed by the main window.

## [video_transcript] Video 4bV0pNalCB0
Source: https://www.youtube.com/watch?v=4bV0pNalCB0
Time: 138.3-269.48s | https://www.youtube.com/watch?v=4bV0pNalCB0&t=138s
ID: `0ef6dabc544dd85a` | Provenance: `whisper_hq`

Runners may support fusion as part of graph optimization. Such optimizations can include fusing multiple steps or transforms in your pipeline's execution graph into a single phase. There are few cases in your pipeline where you may want to prevent the Dataflow service for performing fusion optimizations. Before we discuss graph optimizations further, let's first understand what a fan-out transformation is. In a fan-out transformation, a single element can output hundreds or thousands of times as many elements for example in this diagram a single input element given and value 1 outputs multiple output elements the primary example where fusion is not desirable is in large fan-out transforms where a single element can output hundreds or thousands of times as many elements you can insert a reshuffle after your first power do the data for service never fuses power to operation across an aggregation alternatively you can pass your intermediate p collection as a side input to another power do the data for service always materializes side inputs this will also prevent fusion one of the common service ticket resolutions for performance comes from that old favorite too much logging in the data flow runner logs are sent from all workers to a central location in stack driver thousands of machines all pushing hundreds of logs per second can cause massive back pressure log dot info should be almost always be avoided against pre-collection element granularity this will rarely be useful in logs log dot error should also be carefully considered using a dead letter pattern followed by a count per window of five minutes may be better suited for reporting data errors

