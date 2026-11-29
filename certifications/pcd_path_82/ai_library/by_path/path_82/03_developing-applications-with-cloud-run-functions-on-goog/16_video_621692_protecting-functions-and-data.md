# Protecting functions and data

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `video_621692` (kind: `video`, order: 16)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/505/video/621692, https://www.youtube.com/watch?v=jztPfU2Dgm0

## [page] Securing Cloud Run functions - Protecting functions and data | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621692
ID: `0426af74d4e5aade` | Provenance: `extracted_page`

# Securing Cloud Run functions - Protecting functions and data | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621692

Previous

Mark as completed
Next

## [video_transcript] Video jztPfU2Dgm0
Source: https://www.youtube.com/watch?v=jztPfU2Dgm0
Time: 0.0-133.22s | https://www.youtube.com/watch?v=jztPfU2Dgm0&t=0s
ID: `60748fab8300131c` | Provenance: `whisper_hq`

Let's discuss how you can protect your Cloud Run functions and its data. You can use Cloud Key Management Service to create and manage encryption keys that protect your Cloud Run functions and related data at rest. The keys are known as Customer Managed Encryption Keys and are owned by you and not controlled by Google. can be stored as software keys in an HSM cluster or externally. Deploying a function with a CMEK protects the data associated with it by using an encryption key that only you can access. If the key is disabled or destroyed, no one, including you, can access the data that is protected by the key. The following types of Cloud Run functions data are encrypted when using a CMEK. Function source code uploaded for deployment and stored by Google in cloud storage and used in the build process. The results of the function build process including the container image, build from your function source code and each instance of the function that is deployed. The data at rest for internal event transport channel. To set up CMEK for Cloud Run functions, create a single region encryption key. To store your function images, create an Artifact Registry repository with the CMEK enabled. Use the same key for the repository as the one used to enable CMEK for the function. Grant the Cloud Run functions, Artifact Registry and Cloud Storage service accounts access to the key. Enable CMEK on your function. A sample use case for using CMEX involves storing and accessing objects in cloud storage buckets. You can use customer-managed encryption keys on individual objects, or configure your bucket to use a key by default on all new objects added to the bucket. Objects that are uploaded are stored encrypted with the CMEX.

## [video_transcript] Video jztPfU2Dgm0
Source: https://www.youtube.com/watch?v=jztPfU2Dgm0
Time: 133.22-241.36s | https://www.youtube.com/watch?v=jztPfU2Dgm0&t=133s
ID: `6ba9d89f9a14149a` | Provenance: `whisper_hq`

A Cloud Run function can be triggered from event arc whenever there are changes to objects in the Cloud Storage bucket. The function can then retrieve the decrypted object from the bucket in Cloud Storage. You can also implement a function to encrypt individual objects and upload them to Cloud Storage. To use CMEX, you must grant your project's Cloud Storage service account or service agent access to the key. To grant service accounts access to the key, add each service account as a principal of the key and then grant the service account the Cloud KMS CryptoKey Encryptor Decryptor role. The service account email used is that of the Cloud Run Functions service agent, Artifact Registry service agent, Cloud Storage service agent. After setting up an Artifact Registry repository with CMake enabled and granting the required service agents access to your key, you can enable CMEC for your function by deploying the function and specifying the key and repository. Cloud Run Functions uses the primary version of a key for CMEK protection. You cannot specify a particular key version to use when enabling CMEK for your functions. If a key is destroyed or disabled, all the requisite permissions on it are revoked, active instances of functions protected by the key are not shut down. Executions of these functions that are already in progress will continue to run. New executions will fail as long as Cloud Run functions does not have access to the key. Executions that require new function instances will fail.

