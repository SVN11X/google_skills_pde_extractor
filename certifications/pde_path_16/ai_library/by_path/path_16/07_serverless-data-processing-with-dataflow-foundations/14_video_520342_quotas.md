# Quotas

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520342` (kind: `video`, order: 14)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520342, https://www.youtube.com/watch?v=MZN1Jfm-w8U

## [page] IAM, Quotas, and Permissions - Quotas | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520342
ID: `3dbf19475e28d6bf` | Provenance: `extracted_page`

# IAM, Quotas, and Permissions - Quotas | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520342

Previous

Mark as completed
Next

## [video_transcript] Video MZN1Jfm-w8U
Source: https://www.youtube.com/watch?v=MZN1Jfm-w8U
Time: 0.0-130.46s | https://www.youtube.com/watch?v=MZN1Jfm-w8U&t=0s
ID: `967cdaa2f1485e09` | Provenance: `whisper_hq`

In the second section of this module, we look at the quotas to consider when running Dataflow. Let's get started. One of the quotas that Dataflow consumes is CPU. CPU quota is the total number of virtual CPUs across all of your VM instances in a region or zone. Any Google Cloud product that creates a compute engine VM, such as Dataproc, GKE, or AI Notebooks, consumes this quota. CPU quota can be viewed in the UI on the IAM quota page. For example, right now, I am consuming 219 CPUs in the North America Northeast 1 region. Say you want to start a data flow job with 100 workers. If the VM size selected is N1 standard 1, meaning 1 CPU core per VM, the CPU usage will be 100. If the VM size selected is N1 standard 8, that would mean 800 CPUs are needed. If the limit is 600, the job will display an error because the CPU limit has been exceeded. Another quota to consider is the number of in-use IP addresses in each region. The in-use IP address quota limits the number of VMs that can be launched with an external IP address for each region in your project. Like the CPU quota, this quota is shared across all Google Cloud products that create VMs with an external IP address. When you launch a Dataflow job, the default setting is for the VM to launch with an external IP address. Jobs that access APIs and services outside Google Cloud require internet access. However, if your job does not need to access any external APIs or services, you can launch the Dataflow job using internal IPs only, which saves money and conserves the in-use IP address quota. In our next module, we will show you how to launch VMs with internal IPs only. Unlike the CPU quota, the in-use IP address quota is independent of the machine type.

## [video_transcript] Video MZN1Jfm-w8U
Source: https://www.youtube.com/watch?v=MZN1Jfm-w8U
Time: 130.46-272.48s | https://www.youtube.com/watch?v=MZN1Jfm-w8U&t=130s
ID: `38ed8d980fd1d606` | Provenance: `whisper_hq`

There is no difference between launching 150 N1 standard 1s versus 150 N1 standard 8s. In the slide image here, the in-use IP address limit for a few regions is 575. In the previous slide for CPU quota, the maximum number of CPUs per region was 600. When you launch a Dataflow job, the more restrictive quota takes precedence. Let us look at quotas for persistent disks. You can choose between two different types of persistent disks when running Dataflow jobs. You can launch jobs with either legacy hard disk drives or modern solid-state drives. Each disk type has a limit per region that can be used. For example, in the image shown here, Google Cloud products in my project that use HDDs in North America Northeast 1 are consuming 23.5 terabytes of disk space out of the available 102.4 terabytes. To specify the disk type, set the worker disk type flag to the prefix shown in the image, and end it with either pd-ssd or pd-standard. Use pd-standard for hard disk drives and pd-ssd for solid state drives. In the slide example, we set the disk type to ssd using both Python and Java. When you launch a batch pipeline, the ratio of VMs to PDs is one-to-one. For each VM, only one persistent disk is attached. For jobs running shuffle on worker VMs, the default size of each persistent disk is 250 gigabytes. If the batch job is running using shuffle service, the default persistent disk size is 25 gigabytes. Recall that Dataflow Shuffle moves the shuffle operation out of the worker VMs and into the Dataflow service backend, which is why the default persistent disk size attached to the VM is smaller. Note that you can use the disk size GB flag to override the default persistent disk size for batch pipelines using either Shuffle on VM or Dataflow Shuffle.

## [video_transcript] Video MZN1Jfm-w8U
Source: https://www.youtube.com/watch?v=MZN1Jfm-w8U
Time: 272.48-377.4s | https://www.youtube.com/watch?v=MZN1Jfm-w8U&t=272s
ID: `e39ca3da8e901598` | Provenance: `whisper_hq`

shuffle. Streaming pipelines, however, are deployed with a fixed pool of persistent disks. Each worker must have at least one persistent disk attached to it, while the maximum is 15 persistent disks per worker instance. As with batch jobs, streaming jobs can be run either on the worker VMs or on the Dataflow backend. When you run a job using the Dataflow backend, the feature that is used is Dataflow's streaming engine. Streaming engine moves pipeline execution out of the worker VMs and into the Dataflow service backend. For jobs launched to execute in the worker VMs, the default persistent disk size is 400 gigabytes. Jobs launched using streaming engine have a persistent disk size of 30 gigabytes. Just like with batch pipelines, these default persistent disk limits can be overridden using the disk size GB flag. It is important to note that the amount of disk allocated in a streaming pipeline is equal to the max num workers flag. For example, if you launch a job with three workers initially and set the maximum number of workers to 25, 25 disks will count against your quota and not three. To set the maximum number of workers that a pipeline can use, use the maxnum workers flag. This cannot be above 1,000. When you launch a streaming job that does not use Streaming Engine, the flag maxnum workers is required. For streaming jobs that do not use Streaming Engine, the maxnum workers flag is optional. The default is 100.

