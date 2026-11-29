# Deploying Cloud Run functions

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `video_621679` (kind: `video`, order: 3)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/505/video/621679, https://www.youtube.com/watch?v=yNIHL5XXD4I

## [page] Introduction to Cloud Run functions - Deploying Cloud Run functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621679
ID: `3391e3124e2158b5` | Provenance: `extracted_page`

# Introduction to Cloud Run functions - Deploying Cloud Run functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621679

Previous

Mark as completed
Next

## [video_transcript] Video yNIHL5XXD4I
Source: https://www.youtube.com/watch?v=yNIHL5XXD4I
Time: 0.53-112.73s | https://www.youtube.com/watch?v=yNIHL5XXD4I&t=0s
ID: `c799752a5696e1e9` | Provenance: `original_transcript`

Let's review the process to build and deploy Cloud Run functions from source code. The deployment process takes your function source code and configuration settings and builds a runnable image. Cloud Run Functions automatically manages the image in order to handle requests to your function. A user deploying Cloud Run Functions must have the Cloud Functions developer IAM role or a role that includes the same permissions. To deploy Cloud Run Functions a user must also be assigned the service account user IAM role on the cloud run functions runtime service account. You can deploy a function from the Google Cloud console using cloud build using cloud code or with the gcloud CLI. To deploy cloud run functions specify the gen2 flag. The region flag specifies the region in which to deploy your function. The runtime flag specifies the language runtime of your function. The source flag specifies the location of your function source code. The function can be located on your local machine, in cloud storage, or in a source repository. Specify a function or class name in your source code as the entry point of your cloud function with the entry point flag. The function or class code is executed when your function runs. Cloud code is a tool that simplifies the development and deployment of cloud run functions. It It allows you to create, deploy, and invoke functions directly within your IDE, making the process more efficient. To specify the type of trigger and related configuration for your function, provide trigger flags. Refer to the Gcloud Functions Deploy Command documentation for more details. You can specify the location of your function's source code for deployment with the source flag. You can deploy your function from a local machine.

## [video_transcript] Video yNIHL5XXD4I
Source: https://www.youtube.com/watch?v=yNIHL5XXD4I
Time: 112.73-225.97s | https://www.youtube.com/watch?v=yNIHL5XXD4I&t=112s
ID: `146e563141111c74` | Provenance: `original_transcript`

The value of the source flag is a local file system path to the root directory of the function source code. Optionally, use the stage bucket flag to specify a cloud storage bucket to upload your source code to as part of deployment. You can exclude unnecessary files with the .gcloudignore file. Cloud Storage The value of the source flag is the cloud storage path to the bucket that contains the function source code, packaged as a zip file. The function's source files must be located at the root of the zip file. In Cloud Run Functions' first generation, the account performing the deployment needs permission to read from the bucket. In Cloud Run Functions, the Cloud Run Functions service agent needs permission to read from the bucket. Source Repository The value of the source flag is a source repository reference to the location of your function's source code. You can deploy a function source code from a revision in your repository by specifying a revision-slash-revision name in the source repository path. To specify the location of the source code other than the repository root, append the path-slash-source-underscore-directory-underscore-path to the source repository path. The Cloud Run function service agent must have the source repository reader role-slash-source-dot-reader IAM role on the repository. from cloud source repositories also enables you to deploy code hosted in a GitHub or Bitbucket repository. You can also write and deploy a function directly from the Google Cloud Console using the provided inline editor. The editor contains a left pane to view and select source files and the right pane to edit a source file. Let's review the build process for Cloud Run functions. When you deploy a function source code to Cloud Run functions, that source is

## [video_transcript] Video yNIHL5XXD4I
Source: https://www.youtube.com/watch?v=yNIHL5XXD4I
Time: 225.97-289.11s | https://www.youtube.com/watch?v=yNIHL5XXD4I&t=225s
ID: `e346eb34ca2fbd8f` | Provenance: `original_transcript`

stored in a Cloud Storage bucket. Cloud Build is a service that executes builds on Google Cloud infrastructure. Cloud Build automatically builds your function source code into a container image and pushes that image to Artifact Registry. Cloud Run Functions then accesses this image when it needs to run the container to execute your function. The process of building the image is entirely automatic and requires no direct input from you. the Cloud Build API must be enabled for your project. All the resources used in the build process execute in your own user project, and you have access to all the build logs through Cloud Logging. Cloud Run Functions uses Artifact Registry to store the images built from your function's source code. Artifact Registry is a service that is used to store and manage software artifacts in private repositories, including container images and language packages. Artifact Registry integrates with Cloud Build to store the packages from your bills.

