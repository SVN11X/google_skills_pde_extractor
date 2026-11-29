# Beam Basics

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607610` (kind: `video`, order: 2)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607610, https://www.youtube.com/watch?v=YVxAIeQwVgY

## [page] Beam Concepts Review - Beam Basics | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607610
ID: `f787d06636e64a36` | Provenance: `extracted_page`

# Beam Concepts Review - Beam Basics | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607610

Previous

Mark as completed
Next

## [video_transcript] Video YVxAIeQwVgY
Source: https://www.youtube.com/watch?v=YVxAIeQwVgY
Time: 0.51-128.85s | https://www.youtube.com/watch?v=YVxAIeQwVgY&t=0s
ID: `280ebb98a3f9f00f` | Provenance: `whisper_hq`

Hello! My name is Israel Erraiz and I work as a strategic cloud engineer at Google. In this video you will learn the main concepts of Apache Beam and how to apply them to write your own data processing pipelines. Let's start with the main concepts of Apache Beam. The genius of Beam is that it provides abstractions that unify traditional batch programming concepts and stream processing concepts. batch programming and stream processing is a big innovation in data engineering. The four main concepts are peak transforms, peak collections, pipelines, and pipeline runners. A pipeline identifies the data to be processed and the actions to be taken on the data. The data is held on a distributed data abstraction called a peak collection. A A p-collection is immutable. Any change that happens in a pipeline receives one p-collection as input and creates a new p-collection as output. It doesn't change the incoming p-collection. The actions are contained in an abstraction called a p-transform. A p-transform handles input, transformation, and output of the data. The data in a p-collection is passed along a graph from one p-transform to another. Pipeline runners are analogous to container hosts, such as Kubernetes Engine. The identical pipeline can be run on a local computer, in a virtual machine in a data center, or in a service in the cloud, such as Dataflow. The only differences are scale and access to platform-specific services, for instance, Google Cloud Storage. Immutable data is one of the key differences between batch programming and stream processing. The assumption in the von Neumann architecture was that data would be operated on and changed in place. This was very memory efficient, and this made sense when memory was expensive and scarce.

## [video_transcript] Video YVxAIeQwVgY
Source: https://www.youtube.com/watch?v=YVxAIeQwVgY
Time: 128.85-150.21s | https://www.youtube.com/watch?v=YVxAIeQwVgY&t=128s
ID: `07fd4364c75cd3b8` | Provenance: `whisper_hq`

So making a copy of data was expensive. Nowadays, in distributed systems, immutable data where each transform results in a new copy means that there is no need to coordinate access control or sharing of the original ingested data, so it enables or at least it simplifies distributed processing.

