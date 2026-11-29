# Shared VPC

- Module: Serverless Data Processing with Dataflow: Foundations (`course_templates_218`)
- Submodule: `video_520345` (kind: `video`, order: 17)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/218/video/520345, https://www.youtube.com/watch?v=9Rhs482l8vU

## [page] Security - Shared VPC | Google Skills
Source: https://www.skills.google/paths/16/course_templates/218/video/520345
ID: `6e144dc93ae6f5a3` | Provenance: `extracted_page`

# Security - Shared VPC | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/218/video/520345

Previous

Mark as completed
Next

## [video_transcript] Video 9Rhs482l8vU
Source: https://www.youtube.com/watch?v=9Rhs482l8vU
Time: 0.0-108.62s | https://www.youtube.com/watch?v=9Rhs482l8vU&t=0s
ID: `288db97184da32ec` | Provenance: `whisper_hq`

Another security feature you can use with Dataflow is Shared VPC. Dataflow can run in networks that are either in the same project or in a separate project, which we call the host project. When a network exists in a host project, we call the networking setup Shared VPC. Shared VPC lets organization admins delegate administrative responsibilities such as creating and managing instances to others while maintaining centralized control over network resources like subnets, routes, and firewalls. When set to run in a shared VPC, Dataflow works in either a default or custom network. network. The default network is the one automatically set by Google Cloud when you create a project. A custom network is one where you create the network and define the regions and the subnets in the network. When setting the number of workers to use, remember to have enough IP addresses available. For example, if you have a subnet with a slash 29 subnet and no other VMs running in it, The maximum number of Dataflow workers that you can launch is 4. Finally, the Dataflow service account needs the compute network user role in the host project, on either a project level or subnet level. We show the difference between using the network and subnetwork flags here. In the Python example, the Dataflow service account has the compute network role set at the project level and the user wants to deploy to the default network. In the Java example, the Dataflow service account's permissions are defined at the subnet level and the user is launching the job in a custom subnet.

