# Integration Testing

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614244` (kind: `video`, order: 26)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614244, https://www.youtube.com/watch?v=mVeOcJs2GSM

## [page] Testing and CI/CD - Integration Testing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614244
ID: `06ee904956e37adb` | Provenance: `extracted_page`

# Testing and CI/CD - Integration Testing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614244

Previous

Mark as completed
Next

## [video_transcript] Video mVeOcJs2GSM
Source: https://www.youtube.com/watch?v=mVeOcJs2GSM
Time: 0.53-104.85s | https://www.youtube.com/watch?v=mVeOcJs2GSM&t=0s
ID: `0a75b7dcfb967b5d` | Provenance: `whisper_hq`

Now that we've gotten through the overview of unit testing, let's take a look at integration testing in some detail. An actual pipeline reads from two data sources and writes to BigQuery. Integration tests create a smaller amount of data and assert that the output of the transforms are what we expect. For large integration tests, we work with data on closer to a production scale. To do this, we can clone data from a production project to a non-production project. This diagram looks at a batch pipeline reading from two sources on Cloud Storage and writing to BigQuery. We can use a storage transfer service to copy Cloud Storage data. We can copy a BigQuery data set or even work with the production data set as read-only. Let's take a look at large integration testing for streaming pipelines. One of the nice things about streaming data sources like Cloud PubSub is that you can easily attach extra subscriptions to a topic. This comes at an extra cost, but for any major updates, you should consider cloning the production environment and running through the various lifecycle events. To clone the PubSub stream, you can simply create a new subscription against the production topic. You may also consider doing this activity on a regular cadence, such as after you have had a certain number of minor updates to your pipelines. The other option this brings is the ability to carry out A-B testing. This can be dependent on the pipeline and on the update, But if the data you're streaming can be split, for example on entry to the topic, and the sinks can tolerate different versions of the transforms, then this gives you a great way to ensure everything goes smoothly in production. In integration tests, we typically test the entire pipeline without sources and sinks.

## [video_transcript] Video mVeOcJs2GSM
Source: https://www.youtube.com/watch?v=mVeOcJs2GSM
Time: 104.85-123.81s | https://www.youtube.com/watch?v=mVeOcJs2GSM&t=104s
ID: `6c13e01d39b285d9` | Provenance: `whisper_hq`

In this example, we see a PTransform subclass called WeatherStatsPipeline that summarizes integers representing weather data. We create a test pipeline instance and test WeatherStats pipeline by creating a p-collection of integers and asserting that the results of the pipeline transformations match the data we expect.

