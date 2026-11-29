# Splittable DoFn

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607633` (kind: `video`, order: 25)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607633, https://www.youtube.com/watch?v=mrIXRzqDSJg

## [page] Sources and Sinks - Splittable DoFn | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607633
ID: `8fc1730f576a0b30` | Provenance: `extracted_page`

# Sources and Sinks - Splittable DoFn | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607633

Previous

Mark as completed
Next

## [video_transcript] Video mrIXRzqDSJg
Source: https://www.youtube.com/watch?v=mrIXRzqDSJg
Time: 0.18-106.42s | https://www.youtube.com/watch?v=mrIXRzqDSJg&t=0s
ID: `d9b97b420643c4c7` | Provenance: `whisper_hq`

Splittable do functions, or doFunds, enhance the sources and generic do function capabilities. Sources, going forward, will be able to utilize splittable do functions for both streaming and batch. This brings Beam's unified batch and streaming programming model closer to fruition. Splittable do functions are a generalization of a do function that gives it core capabilities of a source, splitability, and the ability to report back the metrics that you learned about earlier in this module, such as progress. Progress and other metrics then allow you to know how far along a bundle is and how far it has to go. This enables the ability for the work to be split into multiple bundles. The splittable do functions also keep the syntax, flexibility, modularity, and ease of coding from the do function syntax. When you read a file, the splittable do function allows you to set the restrictions, such as a sequence of blocks, on where the files are read to. Splittable do functions allow you to build custom sources with ease. The function is a do function with additional parameters, such as restriction tracker, as shown in this Java example. You need to define an initial restriction that will create a restriction describing complete unit of work. This is shown with the function defInitialRestriction in this Python example. One way to accelerate your development of a dataflow pipeline is to refer to the open source code as a basis for your code. There are many examples in Python and in Java in the links provided. Thanks for listening!

