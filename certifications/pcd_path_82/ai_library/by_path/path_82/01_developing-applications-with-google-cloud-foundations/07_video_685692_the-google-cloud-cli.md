# The Google Cloud CLI

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685692` (kind: `video`, order: 7)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685692, https://www.youtube.com/watch?v=gesXRyOUwsI

## [page] Getting started with Google Cloud development - The Google Cloud CLI | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685692
ID: `7e4cd420e91cb1d0` | Provenance: `extracted_page`

# Getting started with Google Cloud development - The Google Cloud CLI | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685692

Previous

Mark as completed
Next

## [video_transcript] Video gesXRyOUwsI
Source: https://www.youtube.com/watch?v=gesXRyOUwsI
Time: 0.0-122.86s | https://www.youtube.com/watch?v=gesXRyOUwsI&t=0s
ID: `0b7eea4dadda2712` | Provenance: `whisper_hq`

Next, we look at the Google Cloud CLI. The Google Cloud Command Line Interface, or GCloud CLI, provides tools to manage Google Cloud services from the command line or in automated scripts. These tools provide the functionality of the cloud APIs in an easy-to-use command line interface. They automate the process of sending credentials in the cloud API calls and combine multiple cloud API calls when required to complete a single common task. You can use the G Cloud CLI to perform most tasks allowed by the cloud APIs. For example, you can manage virtual machines or deploy applications to run on Google Cloud. The G Cloud CLI includes many command line tools. For example, G Cloud interacts with Google Cloud services and BQ runs queries and manages data in BigQuery. Other command line tools can be used to manage Kubernetes, emulate Google Cloud services like Firestore or PubSub, cloud, or create infrastructure by using Terraform. The Gcloud CLI tool lets you perform most common tasks on Google Cloud, including creating and managing resources for many services. This example command, gcloud compute instances list, shows the Compute Engine virtual machine instances for your project. The Gcloud CLI tool also lets you manage the Google Cloud CLI tools. The command gcloud components list describes each of the CLI components. Each component is listed as not installed, update available, or installed at the latest version. To install a component at the current CLI version, use the gcloud components install command. For example, to install the Kubernetes Cluster Manager kubectl, you'd run the command gcloud components install kubectl. You can update your version of the Google Cloud CLI with the command gcloud components update. Next, we discuss the G Cloud and BQ CLI tools.

## [video_transcript] Video gesXRyOUwsI
Source: https://www.youtube.com/watch?v=gesXRyOUwsI
Time: 122.86-186.04s | https://www.youtube.com/watch?v=gesXRyOUwsI&t=122s
ID: `a1a0473dc767bb8e` | Provenance: `whisper_hq`

Cloud Storage provides reliable, secure, and highly performant object storage. G Cloud Storage can be used to create and manage buckets and objects. G Cloud Storage buckets creates, lists, deletes, and manages access control lists for buckets. gcloud-storage-objects manages objects and their access control lists. Other gcloud-storage commands can be used to copy, move, list, and delete objects. This gcloud-storage-cp command example copies a file from your local machine into a cloud storage bucket. BQ is a command line tool for BigQuery. Google Cloud serverless, highly scalable, cost-effective data warehouse. BQ can be used to manage datasets, tables, and other BigQuery entities, but its primary purpose is running queries. This example query searches for all occurrences of a word in a sample public dataset that contains the complete word index of of Shakespeare's works.

