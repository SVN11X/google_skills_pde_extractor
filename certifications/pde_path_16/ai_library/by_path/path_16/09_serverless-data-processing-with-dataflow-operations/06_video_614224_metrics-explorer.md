# Metrics Explorer

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614224` (kind: `video`, order: 6)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614224, https://www.youtube.com/watch?v=sUaiJ_SnfMc

## [page] Monitoring - Metrics Explorer | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614224
ID: `5fb01de350f19645` | Provenance: `extracted_page`

# Monitoring - Metrics Explorer | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614224

Previous

Mark as completed
Next

## [video_transcript] Video sUaiJ_SnfMc
Source: https://www.youtube.com/watch?v=sUaiJ_SnfMc
Time: 0.34-101.7s | https://www.youtube.com/watch?v=sUaiJ_SnfMc&t=0s
ID: `31ba24b0950343a8` | Provenance: `whisper_hq`

We've explored the Dataflow UI and its monitoring capabilities, let's look at how Cloud Monitoring Metrics Explorer can be used with Dataflow. Cloud Monitoring Metrics Explorer is the sink into which all the Dataflow metrics we've seen are exported. You can explore Dataflow metrics using the Metrics Explorer and build custom dashboards to view them. The available metrics range from plotting the job status to custom metrics that you create. Here is an example of a custom dashboard using cloud monitoring. This dashboard shows the data watermark lag across all pipelines that start with a specific name. What other metrics can be used? It depends on what you want to measure. Some metrics that can be used are shown on this page. For example, if you want to see if your job failed, set isFailed to greater than zero and filter by job name. If you want to see if a dependency is failing, set up a counter to measure the number of times the dependency is called and plot the results using the user counter metric. You may have noticed that most of the graphs we looked at had a create alerting policy button. Cloud monitoring gives you the ability to create alerts and be notified when a certain metric crosses a specific threshold. Where can this be useful? In streaming pipelines, if an element fails to get processed, it is retried indefinitely. Streaming pipelines have no concept of failure unless you specifically cancel or drain the job you can catch indefinite retries by setting an alert if system latency increases over a predefined value every time an alert is triggered an incident and a corresponding event are created if you specified a notification mechanism in the alert such as an email or sms you will also

## [video_transcript] Video sUaiJ_SnfMc
Source: https://www.youtube.com/watch?v=sUaiJ_SnfMc
Time: 101.7-128.2s | https://www.youtube.com/watch?v=sUaiJ_SnfMc&t=101s
ID: `1c8840e7d4b7f0c3` | Provenance: `whisper_hq`

receive a notification the alerting policies provided are on a per pipeline basis but you can build your own custom alerting policy grouping more than one pipeline using cloud monitoring This is the end of this module. You should now be able to navigate the Dataflow job details UI, interpret job metric graphs to diagnose pipeline regressions, and set up alerts on Dataflow jobs using cloud monitoring.

