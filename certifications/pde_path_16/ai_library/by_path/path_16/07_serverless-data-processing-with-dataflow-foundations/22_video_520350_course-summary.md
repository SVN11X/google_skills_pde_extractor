# Course Summary

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520350` (kind: `video`, order: 22)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520350, https://www.youtube.com/watch?v=ifv7vuTUVeM

## [page] Summary - Course Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520350
ID: `cad1d505e9cb5595` | Provenance: `extracted_page`

# Summary - Course Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520350

Previous

Mark as completed
Next

## [video_transcript] Video ifv7vuTUVeM
Source: https://www.youtube.com/watch?v=ifv7vuTUVeM
Time: 0.51-113.43s | https://www.youtube.com/watch?v=ifv7vuTUVeM&t=0s
ID: `30c2ed86b1f91ee3` | Provenance: `whisper_hq`

Hi, it's Mehran again. Congratulations. You've made it to the end of the Foundations course of Serverless Data Processing with Dataflow. Let's recap what you've learned. In this course, we started with the refresher of what Apache Beam is and its relationship with Dataflow. Apache Beam is an open source programming model with a unified approach for batch and streaming pipelines so that you don't have to manage multiple data processing architectures. No more Lambda architectures. Dataflow is a fully managed distributed data processing engine for Apache Beam pipelines integrated within the Google Cloud ecosystem. Dataflow automates the provisioning and orchestration of worker machines and uses techniques like horizontal autoscaling and dynamic work rebalancing to achieve the lowest total cost of ownership. Next, we talked about the Apache Beam vision and the benefits of the Beam portability framework. Thanks to the interoperability layer introduced by the Portability API, Dataflow pipelines can leverage new features such as custom containers and multi-language pipelines. The Beam Portability Framework achieves the vision that a developer can use their favorite programming language with their preferred execution backend. Dataflow's Runner v2 implementation offers this portable architecture on Dataflow and can be enabled via a pipeline option without rewriting a single line of code. Another aspect that we looked at is how Dataflow allows you to separate compute and storage while saving money. The Shuffle service helps batch pipelines scale seamlessly to hundreds of terabytes without any tuning required by offloading the Shuffle operation from worker VMs onto the Dataflow service back end. Because operations are carried out on a service back end,

## [video_transcript] Video ifv7vuTUVeM
Source: https://www.youtube.com/watch?v=ifv7vuTUVeM
Time: 113.43-220.31s | https://www.youtube.com/watch?v=ifv7vuTUVeM&t=113s
ID: `bdebd2301f2e03cd` | Provenance: `whisper_hq`

Pipelines consume less CPU, memory, and persistent storage. The same principle applies for streaming pipelines with Streaming Engine, which offloads Windows state storage from the persistent disk attached to workers onto a backend service. This significantly improves autoscaling and data latency and also reduces the resource footprint for your streaming pipeline. We finished this module with Flexible Resource Scheduling, or FlexRS, that can help you save in costs for your batch pipelines by using a combination of preemptible VMs and our Shuffle backend. And the best thing about all of these features is that you can enable them for your pipelines without rewriting a line of code. All you need to do is pass in a parameter when you deploy the pipeline. We reviewed how identity, access, and management tools interact with your Dataflow pipelines. We learned about different predefined roles for Dataflow users and the different service accounts used to run Dataflow pipelines. Then we looked at which quotas apply to Dataflow jobs, specifically vCPUs, IPs, and persistent disks. Every capacity planning exercise that involves Dataflow workloads should involve estimating consumption needs for these resources. Lastly, we looked at how to implement the right security model for your use case on Dataflow. We learned how to comply with data locality requirements by specifying the region and zone parameters in your job. And we learned about how to run Dataflow jobs with various VPC configurations. We learned how to prevent data exfiltration by disabling public IPs on your Dataflow workers. We ended our discussion on security by covering data encryption on Dataflow. By default, all data at rest is encrypted with Google-managed keys, but Dataflow's integration

## [video_transcript] Video ifv7vuTUVeM
Source: https://www.youtube.com/watch?v=ifv7vuTUVeM
Time: 220.31-234.05s | https://www.youtube.com/watch?v=ifv7vuTUVeM&t=220s
ID: `4fb1a39ebdce1710` | Provenance: `whisper_hq`

with Cloud Key Management Service allows you to bring your own encryption keys to ensure the maximum level of security. I hope you enjoyed this course, and you'll be able to put into practice what you've learned.

