# PubsubIO

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607629` (kind: `video`, order: 21)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607629, https://www.youtube.com/watch?v=E2LtcrrtDpM

## [page] Sources and Sinks - PubsubIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607629
ID: `9fe4fb2bb5784aca` | Provenance: `extracted_page`

# Sources and Sinks - PubsubIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607629

Previous

Mark as completed
Next

## [video_transcript] Video E2LtcrrtDpM
Source: https://www.youtube.com/watch?v=E2LtcrrtDpM
Time: 0.32-108.86s | https://www.youtube.com/watch?v=E2LtcrrtDpM&t=0s
ID: `611cee1765b5b8a3` | Provenance: `whisper_hq`

PubSub is Google's highly scalable and robust messaging service. Dataflow and PubSub often go hand in hand, and you can connect them using PubSub.io. In this Java example, you are reading from a PubSub topic using PubSub.io. This read method automatically creates a subscription when the Dataflow job is deployed, and is destroyed upon termination of the job. job. If you would like to have a subscription remain upon termination of the job, create a subscription and use the from subscription method. Dataflow PubSub IO automatically acknowledges the messages when the data is durably persisted in Dataflow, in other words when it is materialized in the service. By default, PubSub's message timestamp is used for windowing features. It is possible to reassign that value to take advantage of other timestamps. One example would be if you had a reported timestamp from the source versus the published timestamp in the message, you could use the reported timestamp to compute your windows and other calculations. A common scenario in any data pipeline is the ability to capture failures. You want to be able to capture these failures so that you can act upon them. One method is to use a dead letter queue. A dead letter queue is a queue where you divert messages that meet one or more criteria. This could be a failure or a piece of data that you may need to do a second look at. Here is an example of reading from a Kafka system and publishing it to PubSub. There are two scenarios, and you can see the failed messages are divided to a second topic.

