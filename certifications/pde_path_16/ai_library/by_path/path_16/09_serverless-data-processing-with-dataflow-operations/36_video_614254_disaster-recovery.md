# Disaster Recovery

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614254` (kind: `video`, order: 36)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614254, https://www.youtube.com/watch?v=9vg-UbBnB3w

## [page] Reliability - Disaster Recovery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614254
ID: `d28793b27c2e30b4` | Provenance: `extracted_page`

# Reliability - Disaster Recovery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614254

Previous

Mark as completed
Next

## [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 0.56-105.28s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=0s
ID: `b4d1bbb616e81a98` | Provenance: `whisper_hq`

In this video we will look at disaster recovery methods with Dataflow. These methods only apply to streaming pipelines. Data is your most prized asset, which is why it is essential to have a disaster recovery strategy in place for your production systems. One way is to take snapshots of your data source. This capability is supported in many popular relational databases and data warehouses, but what if you are using a messaging application? PubSub offers this capability. You can implement a disaster recovery strategies with two features, PubSub Snapshots, which allows you to capture the message acknowledgement state of a subscription, and PubSub SIG, which allows you to alter the acknowledgement state of messages in bulk. If you are using this strategy, you will have to reprocess messages in the event of a pipeline failure. This means you will have to consider how to reconcile this in your data sync and duplicate some records that have been written twice. Let's go over what we need to do to use PubSub Snapshot to support our disaster recovery requirements. First, you should take snapshots of the PubSub subscription. To do this, you can use the command line interface, CLI in short, or the cloud console. After your PubSub snapshot has been created, you can stop and drain your dataflow pipeline. You can do this using the command line interface or in the job details page of the Dataflow UI. Once your pipeline has stopped processing messages, you can use PubSub's SIG functionality to revert the acknowledgement of messages in your subscription. Again, you can achieve this using the command line tool. Finally, you are ready to resubmit your pipeline. You can launch your pipeline using any of the ways that you use to deploy

## [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 105.28-210.8s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=105s
ID: `db24e0d7e860498c` | Provenance: `whisper_hq`

your Dataflow job, either directly from the development environment or by using the command line tool to launch a template. The example on this slide shows a sample command for a templated job that has been launched with the command line interface. An important caveat to consider is that PubSub messages have a maximum data retention of seven days. This means that after seven days, a PubSub snapshot no longer has any use for your stream processing. If you choose to use PubSub snapshots for your disaster recovery, we recommend that you take snapshots weekly, at a minimum, to ensure that you do not lose any data in the event of a pipeline failure. Using PubSub Snapshots in conjunction with SIG is a good starting point. But when you are using PubSub and Dataflow for your streaming analytics, there are important things to consider. When you use PubSub SIG to restart your data pipeline from a PubSub Snapshot, messages will be reprocessed. This creates a few challenges. First, you might observe duplicate records in your sync. The amount of duplication depends on how many messages were processed between the time of when the snapshot was taken and the time the project line was terminated. In addition to that, data that has been read by your pipeline but yet to be processed and written to sync will need to be processed over again. Remember that Dataflow acknowledges a message from PubSub when it has read the message, not when the record has been written to the sync. This presents a challenge for pipelines with complex transformation logic. For example, if your pipeline is processing millions of messages per second and goes through multiple processing steps, having to reprocess the data represents a significant amount of lost compute.

## [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 212.08-316.96s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=212s
ID: `51910e46472125a5` | Provenance: `whisper_hq`

Lastly, if your pipeline has implemented exactly once processing, windowing logic will be interrupted when you drain and restart your pipeline. Since you have to lose the buffered state when you drain your pipeline, you must conduct a tedious reconciliation exercise if exactly once processing is a requirement for your use case. Luckily, Dataflow also has snapshot capabilities. If you recall, we introduced Dataflow Snapshots as a useful tool for testing and rolling back updates to streaming pipelines in our Testing and CI-CD module. Dataflow Snapshots can also be used over disaster recovery scenarios. Since Dataflow Snapshots save streaming pipeline state, we can restart a pipeline without with processing and flight data. This saves you money whenever you have to restart your pipeline. Moreover, you can restore your pipeline much faster than using the PubSub snapshots in SIG Strategy. This ensures that you have minimal downtime. Datablo snapshots can be created with a corresponding PubSub source snapshot. This helps you coordinate the snapshot of your pipeline with your source. In other words, you can pick up your processing where you left off when you restarted the pipeline. This saves you the hassle of having to manage PubSub snapshots. Let's take a look at how we can use Dataflow snapshots for disaster recovery scenarios. Our first step involves creating the snapshot of the Dataflow pipeline. We can do this directly in the UI with the create snapshot button in the menu bar. You will be prompted to create a snapshot with or without sources. If your pipeline is using PubSub, we recommend that you select the with sources option. you can also create a snapshot using the command line interface next we need to stop and drain your dataflow pipeline

## [video_transcript] Video 9vg-UbBnB3w
Source: https://www.youtube.com/watch?v=9vg-UbBnB3w
Time: 316.96-401.68s | https://www.youtube.com/watch?v=9vg-UbBnB3w&t=316s
ID: `13645ba3adfd1479` | Provenance: `whisper_hq`

this is also possible in both the ui and using the command line interface lastly we create a new job from the snapshot this is accomplished by passing in the snapshot id into a parameter when you deploy your job from your deployment environment since dataflow snapshots like its pub sub counterpart has a maximum retention of seven days, we recommend scheduling a coordinated Dataflow and PubSub snapshot at least once a week. This means that if your pipeline goes down, you have a point in time in the past seven days from which you can restart processing, ensuring you can almost always avoid any data loss scenario. You can use Cloud Composer or Cloud Scheduler to schedule this weekly snapshot. Snapshots are located in the region of their origin job. create a job from a snapshot you must launch the job in the same region. This is useful for zonal outages. If a zone goes down you can relaunch the job from a snapshot in a different zone in the same region. This protects your workloads against zonal outages. However, dataflow snapshots cannot help you migrate in a different region in the event of a regional outage. The best action to take in that event is to wait for the region to come back online or to relaunch the job in a new region without a snapshot if you've taken a snapshot though you can ensure that your data is not lost

