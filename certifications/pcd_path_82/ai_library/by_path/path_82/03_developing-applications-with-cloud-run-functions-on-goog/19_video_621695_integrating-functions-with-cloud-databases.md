# Integrating functions with cloud databases

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `video_621695` (kind: `video`, order: 19)
- Chunks: 6 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/505/video/621695, https://www.youtube.com/watch?v=y0DLEzwh2Ew

## [page] Integrating with cloud databases - Integrating functions with cloud databases | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621695
ID: `62c1c3f4172ce1b9` | Provenance: `extracted_page`

# Integrating with cloud databases - Integrating functions with cloud databases | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621695

Previous

Mark as completed
Next

## [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 0.59-122.89s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=0s
ID: `2920f78f4aa4f84f` | Provenance: `whisper_hq`

In this module, we discuss how you can integrate your functions with cloud databases. You'll learn how to securely connect your functions to read and write data from and to Firestore and Memorystore databases in Google Cloud. In this module, we first discuss how to connect Cloud Run functions to Memorystore, Google Cloud's cache service, and discuss how you can use environment variables with Cloud Run functions. We'll then discuss how you can connect Cloud Run functions to Firestore and how you can use secrets with Cloud Run functions. You'll then complete a lab on integrating Cloud Run functions with Firestore. Finally, we review what was discussed in this module. Let's begin. You can integrate Cloud run functions with Firestore, Cloud SQL, Spanner, Bigtable, BigQuery, and with Memorystore, Google Cloud's in-memory cache service. In this module, we discuss how you can connect your Cloud Run functions to Memorystore and Firestore. For information about connecting to other cloud databases, refer to the documentation. Memorystore is a Google Cloud service that provides a highly available, scalable, and secure in-memory cache solution for Redis and Memcached. It's a fully managed service that automates provisioning, replication, failover, and patching. It's also integrated with IAM for secure access and with cloud monitoring for service monitoring and alerting. For a complete list of features, see the memory store documentation. Redis is an open source in-memory data structure store used as a database, cache, message broker, and streaming engine. Memcached is an open-source distributed memory object caching system. You can connect to a Redis instance from Cloud Run functions by using serverless

## [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 122.89-245.91s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=122s
ID: `e6c7d6b9338676ac` | Provenance: `whisper_hq`

VPC access. Once you've determined your Redis instance's authorized VPC network, you create a serverless VPC access connector in the same region as your function. Then, attach the connector to the Redis instance's authorized VPC network. Specify the network, region, and IP address range when the VPC connector is created. Ensure that the connector is in a ready state before using it. Deploy the function specifying the path and name of the connector, and environment variables for the Redis host IP address and port. Your function code can then use these environment variables to instantiate a client that connects to the Redis service. To invoke the function, send an HTTP GET request to the function's URL endpoint. The source code for this function can be found on GitHub. Cloud Run Functions supports the use of environment variables. Environment variables are key value pairs that can be set for Cloud Run Functions at deployment time. The variables are accessed by a function code at runtime or as configuration information for the buildpack system. They are stored in the Cloud Run Functions backend, are bound to a single function, and exist within the same function lifecycle. You can provide the environment variable key value pairs when you deploy your function with the Gcloud CLI or in the Google Cloud Console. You can store them in a YAML file in source control and provide the name of the file during function deployment. For more information on using environment variables with Cloud Run functions, see the documentation. To access runtime environment variables in your function written in Python, use the OS module. To access environment variables in other language runtimes, view the samples in the documentation on the Cloud Run Functions website.

## [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 247.51-378.93s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=247s
ID: `9476dc1338ef0979` | Provenance: `whisper_hq`

Let's now discuss how you can connect Cloud Run Functions to Firestore. Firestore is a Google Cloud service that provides a fully managed serverless NoSQL document database. It provides high availability, scalability with no maintenance Windows or downtime required, and multi-region replication. You store a set of key-value pairs, known as a document in Firestore, and all documents are stored in collections. For a complete list of features, see the Firestore documentation. You can extend Firestore's capabilities with Cloud Run functions by handling events that are triggered by changes in your Firestore database. By implementing function code to handle these events, you can easily add server-side functionality to your application without running your own servers. You can implement your function code to handle Firestore events that occur when a document is created, updated, deleted, or when any of these events occur. These events are exposed by the Cloud Run functions for Firebase SDK that you use in your function's source code. Triggers for Cloud Run functions are available only for Firestore in native mode. It is not available for Firestore in datastore mode. Functions that are triggered on Firestore events must specify a document path and an event type. The document path can reference a specific document or a wildcard pattern and must not contain a trailing slash. When a function is triggered, a snapshot of the data related to the event is available to the function. You can use this snapshot to read from or write to the document that triggered the event. The document snapshot data before and after the update is available to the function. Each function invocation is associated with a specific document in your Firestore database.

## [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 378.93-503.89s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=378s
ID: `99312c73546265f5` | Provenance: `whisper_hq`

You can access that document as a document reference in the ref property of the snapshot returned to your function. This document reference comes from the Firestore Node.js SDK and includes methods that enable you to modify the document that triggered the function. You can also read and write data of documents other than the one that triggered the function using the Firebase Admin SDK. function supports the use of secrets. Let's review how you can use secrets with Cloud Run functions. When your function code needs to access certain databases or APIs, it will need to provide credentials like a database username password or API key. This kind of sensitive information should be securely stored and accessed by the function when it executes. You can use secrets and Google Cloud secret manager to store this information. A secret is an object that contains a collection of metadata like replication locations, labels, permissions, and other information, and the secret versions. A secret version stores the actual secret data, such as an API key or password, as a text string or binary blob. To create and manage secrets, you must enable the Secret Manager API. To access a secret, your function must first be granted access to the secret. This is achieved by granting the appropriate role role slash secret manager dot secret accessor to the function's runtime service account on the secret. To make the secret available to your function, you can mount the secret as a volume so that the function can access it from a file. Mounting the secret as a volume allows your function to reference the latest version of the secret each time the file is read. You can also pass the secret to the function as an environment variable. Because environment variables are resolved at

## [video_transcript] Video y0DLEzwh2Ew
Source: https://www.youtube.com/watch?v=y0DLEzwh2Ew
Time: 503.89-586.75s | https://www.youtube.com/watch?v=y0DLEzwh2Ew&t=503s
ID: `4f3b185279f03c9c` | Provenance: `whisper_hq`

function instance start up time, with this method your function would have access to a specific version of the secret. To provide your function access to a secret that is in a different project than your function, grant your function's runtime service account access to the secret as previously described. Make the secret available to the function by specifying the secret's resource path that includes the project ID and secret name. A sample use case of using a secret is when your function must access an external service or API that requires an API key to identify the calling application. The key is considered a sensitive piece of information, so it is stored as a secret using Secrets Manager. Write your function code to access the secret by reading the contents of a file or environment variable. The file path is provided when the function is deployed. When deploying the function, provide the secret name and the method to access the secret. The method can be a mounted file path or environment variable. To access the secret, the function's runtime service account must be granted the secret manager secret accessor role on the secret. the API from the function with the secret value which is the API key.

