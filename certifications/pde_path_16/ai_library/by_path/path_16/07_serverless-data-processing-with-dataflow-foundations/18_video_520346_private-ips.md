# Private IPs

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520346` (kind: `video`, order: 18)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520346, https://www.youtube.com/watch?v=eRxjBww2n8Y

## [page] Security - Private IPs | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520346
ID: `c1d68add6bfdbda3` | Provenance: `extracted_page`

# Security - Private IPs | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520346

Previous

Mark as completed
Next

## [video_transcript] Video eRxjBww2n8Y
Source: https://www.youtube.com/watch?v=eRxjBww2n8Y
Time: 0.0-97.8s | https://www.youtube.com/watch?v=eRxjBww2n8Y&t=0s
ID: `be8d070ac388a392` | Provenance: `whisper_hq`

Another security feature you can use with Dataflow is disabling external IP usage. This blocks the workers from accessing the internet, thus securing your data processing infrastructure. By not using public IP addresses for your Dataflow workers, you also lower the number of public IP addresses you consume against your in-use IP address quota. With public IPs turned off, you can still perform administrative and monitoring tasks. on Dataflow. By default, the Dataflow service assigns workers both public and private IP addresses. When you turn off public IP addresses, the Dataflow pipeline can access resources only in the following places. Another instance in the same VPC network, a shared VPC network, or a network with VPC network peering enabled. If your pipeline is communicating with other Google services and APIs and is in a custom network, private Google access must be enabled for the subnetwork your worker will be launched in. If you disable private Google access and have no other way of reaching the internet, such as Cloud NAT, the VM instances can no longer reach Google Cloud APIs and services. To use private IPs only, two flags need to be added. The first flag to specify is either the network or sub-network the workers should run in. The second flag, no use public IPs, lets Dataflow know that you want to launch the workers with internal IP addresses only.

