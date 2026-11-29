# 01. Developing Applications with Google Cloud: Foundations

- Path: `82` | Module ID: `course_templates_874`
- Submodules: 56 | Total chunks: 235

## Tabla de contenidos

- 00. Developing Applications with Google Cloud: Foundations (`overview`, 1 chunks)
- 01. Course introduction (`video`, 3 chunks)
- 02. Best practices for cloud application development (1) (`video`, 5 chunks)
- 03. Best practices for cloud application development (2) (`video`, 5 chunks)
- 04. Quiz: Best practices for cloud application development (`quiz`, 1 chunks)
- 05. Overview (`video`, 2 chunks)
- 06. Cloud APIs and the Google Cloud SDK (`video`, 2 chunks)
- 07. The Google Cloud CLI (`video`, 3 chunks)
- 08. Cloud Client Libraries (`video`, 3 chunks)
- 09. Cloud Shell and Cloud Code (`video`, 4 chunks)
- 10. Quiz: Getting started with Google Cloud development (`quiz`, 1 chunks)
- 11. Summary (`video`, 2 chunks)
- 12. Overview (`video`, 2 chunks)
- 13. Cloud Storage and databases (`video`, 5 chunks)
- 14. BigQuery, Memorystore, and product comparisons (`video`, 3 chunks)
- 15. Lab overview (`video`, 2 chunks)
- 16. Developing Applications with Google Cloud: Storing Application Data (`lab`, 28 chunks)
- 17. Quiz: Data storage options (`quiz`, 1 chunks)
- 18. Summary (`video`, 2 chunks)
- 19. Overview (`video`, 2 chunks)
- 20. Authorization with IAM (`video`, 4 chunks)
- 21. Authenticating to Google APIs and service accounts (`video`, 4 chunks)
- 22. Choosing an authentication method (`video`, 6 chunks)
- 23. Other authentication/authorization methods (`video`, 3 chunks)
- 24. Using Secret Manager (`video`, 4 chunks)
- 25. Quiz: Handling authentication and authorization (`quiz`, 1 chunks)
- 26. Summary (`video`, 2 chunks)
- 27. Overview (`video`, 2 chunks)
- 28. Using pre-trained machine learning models (`video`, 3 chunks)
- 29. Intro to generative AI (`video`, 5 chunks)
- 30. Lab overview (`video`, 2 chunks)
- 31. Developing Applications on Google Cloud: Adding User Authentication and Intelligence to Your Application (`lab`, 34 chunks)
- 32. Quiz: Adding intelligence to your application (`quiz`, 1 chunks)
- 33. Summary (`video`, 2 chunks)
- 34. Overview (`video`, 2 chunks)
- 35. Continuous integration and delivery (`video`, 4 chunks)
- 36. Containers and building application images (`video`, 4 chunks)
- 37. Quiz: Deploying applications (`quiz`, 1 chunks)
- 38. Summary (`video`, 2 chunks)
- 39. Overview (`video`, 3 chunks)
- 40. Compute Engine (`video`, 3 chunks)
- 41. Google Kubernetes Engine (`video`, 6 chunks)
- 42. Cloud Run (`video`, 6 chunks)
- 43. Comparisons (`video`, 4 chunks)
- 44. Quiz: Compute options for your application (`quiz`, 1 chunks)
- 45. Summary (`video`, 2 chunks)
- 46. Overview (`video`, 2 chunks)
- 47. Google Cloud Observability (`video`, 4 chunks)
- 48. Logging and metrics (`video`, 5 chunks)
- 49. Error Reporting (`video`, 3 chunks)
- 50. Managing performance (`video`, 4 chunks)
- 51. Lab overview (`video`, 2 chunks)
- 52. Developing Applications on Google Cloud: Deploying and Maintaining Your Application (`lab`, 22 chunks)
- 53. Quiz: Monitoring and performance tuning (`quiz`, 1 chunks)
- 54. Summary (`video`, 2 chunks)
- 55. Course resources (`document`, 2 chunks)

## 00. Developing Applications with Google Cloud: Foundations (`overview`)
Sources: https://partner.skills.google/paths/82/course_templates/874

### [page] Developing Applications with Google Cloud: Foundations
Source: https://partner.skills.google/paths/82/course_templates/874
ID: `1ac75640b5622756` | Provenance: `extracted_page`

# Developing Applications with Google Cloud: Foundations

Origen: https://partner.skills.google/paths/82/course_templates/874

Course

# Developing Applications with Google Cloud: Foundations

6 hours 45 minutes

Introductory

Updated about 1 month ago

Start

167

In this course, you learn the fundamentals of application development on Google Cloud. You learn best practices for cloud applications, and how to select compute and data options to match your application use cases. You're introduced to generative AI and how it's used to help build applications. You learn about authentication and authorization, application deployment, continuous integration and delivery, and monitoring and performance tuning for your applications running in Google Cloud. Using lectures and hands-on labs, you learn how to get started building and running applications on Google Cloud.

Earn a badge today!

## 01. Course introduction (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685686, https://www.youtube.com/watch?v=5DM37qJcZe4

### [page] Introduction - Course introduction | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685686
ID: `bd8f41ebb75ed5fd` | Provenance: `extracted_page`

# Introduction - Course introduction | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685686

Previous

Mark as completed
Next

### [video_transcript] Video 5DM37qJcZe4
Source: https://www.youtube.com/watch?v=5DM37qJcZe4
Time: 2.03-112.05s | https://www.youtube.com/watch?v=5DM37qJcZe4&t=2s
ID: `815b43add929ca65` | Provenance: `whisper_hq`

Running your applications in the cloud can provide many benefits, including scalability, high availability, global access, and decreased operational costs. Cloud application development can also involve a multitude of processes and tools. Google Cloud provides many services and products that can help you streamline the application development process and run your applications efficiently and securely. In the Developing Applications with Google Cloud Foundations course, learn the fundamentals of application development on Google Cloud. You learn best practices for cloud applications and how to select compute and data options to match application use cases. You learn about Google services for continuous integration and delivery, how to deploy your applications, and how to monitor your applications as they run in Google Cloud. You also learn how Google Cloud helps you build authentication, authorization, security, and artificial intelligence into your applications. Hi, my name is Mike, and I'm a technical curriculum developer here at Google Cloud. This course introduces you to the application development process and services provided by Google Cloud. This content is for application developers, architects, and cloud engineers who want to build applications by using the many powerful platforms and services. Through a series of video lectures, quizzes, and hands-on labs, you get an introduction to the application development process provided by Google Cloud. You'll learn best practices for application development in the cloud, understand how to choose the appropriate data storage option for application use cases, use authentication and authorization to secure an application, and describe use cases for the different Google Cloud Compute options used for running applications.

### [video_transcript] Video 5DM37qJcZe4
Source: https://www.youtube.com/watch?v=5DM37qJcZe4
Time: 112.05-113.51s | https://www.youtube.com/watch?v=5DM37qJcZe4&t=112s
ID: `06515e676444e225` | Provenance: `whisper_hq`

Welcome, and let's get started.

## 02. Best practices for cloud application development (1) (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685687, https://www.youtube.com/watch?v=zYerAL_nw2U

### [page] Best practices for cloud application development - Best practices for cloud application development (1) | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685687
ID: `29cd9738387626c7` | Provenance: `extracted_page`

# Best practices for cloud application development - Best practices for cloud application development (1) | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685687

Previous

Mark as completed
Next

### [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 0.3-121.16s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=0s
ID: `0d3af2ec8dab4d5e` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud Foundations, Module 1, Best Practices for Cloud Application Development. Before we discuss the details of Google Cloud Application Development, we look at some best practices for application development in the cloud. Applications that run in the cloud must be built to handle global reach. Your application should be responsive and accessible to users across the world. Scalability and High Availability Your application should be able to handle high traffic volumes reliably. The application architecture should use the capabilities of the underlying cloud platform to scale elastically in response to changes in load. Security Your application and the underlying infrastructure should implement security best practices. Depending on the use case, you might be required to isolate your user data in a specific region for security and compliance reasons. Here are some best practices for managing your application code and environment. First, store your code in a code repository in a version control system such as Git. Using a code repository will enable you to track changes to your source code and set up systems for continuous integration and delivery. Second, do not store external dependencies such as JAR files or external packages in your code repository. Instead, depending on your application platform, explicitly declare your dependencies with their versions and install them by using a dependency manager. For example, in a Node.js application, you can declare your application dependencies in a package.json file and later reinstall them by using the npm install command. Third, separate your configuration settings from your code. Do not store configuration settings as constants in your source code.

### [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 122.2-237.1s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=122s
ID: `24b0eee8374cc67d` | Provenance: `whisper_hq`

Instead, specify configuration settings as environment variables. Passing configuration by using environment variables lets you modify settings between development, test, and production environments, which ensures that the tested code is used in production. application. Instead of implementing a monolithic application, consider implementing or refactoring your application as a set of microservices. Most applications are changed significantly over time. In a monolithic application, the codebase might become bloated. It can be difficult to determine all code that needs to change when implementing a new feature. Packages or components of the application can have tangled dependencies. The entire application must be deployed and tested, even if a change is only made to a small part of the codebase. Monolithic applications increase the effort and risk when feature changes and bug fixes are done. Microservices let you restructure your application components in relation to your business boundaries. Refactoring a monolithic application into microservices may require significant time and effort, but the benefits gained can be worth the cost. The codebase for each microservice is modular. It's easy to determine where the code needs to be changed. Each service can be updated, tested, and deployed independently, without requiring its customers to change simultaneously. Each service can be scaled independently, depending on the load. Ensure that you evaluate the costs and benefits of optimizing and converting a monolithic application into one that uses a microservices architecture. Cloud operations can have unpredictable response times and can make your application seem slow. Keep the operations that happen in the user thread at a minimum. Perform back-end operations asynchronously.

### [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 237.1-351.34s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=237s
ID: `8492dde46016abb1` | Provenance: `whisper_hq`

Use event-driven processing where possible. For example, if your application processes uploaded images, you can use a cloud storage bucket to store the uploaded images. You can then implement a function or service in Cloud Run that is triggered whenever a new image is uploaded. The function processes the image and uploads the results to a different cloud storage location. Design application components so that they are loosely coupled at runtime. Tightly coupled components can make an application less resilient to failures, spikes in traffic, and changes to services. An event or message queue can be used to implement loose coupling, perform asynchronous processing, and buffer requests if traffic spikes. You can use an event arc trigger as an event queue or a PubSub topic as a message queue. The order and inventory services are loosely coupled, which allows them to operate independently. In the context of HTTP API payloads, customers of HTTP APIs should bind loosely with the publishers of the API. In the example, the email service retrieves information about each customer from the customer service. The customer service returns the name, age, and email address to the customer in its payload. To send an email, the email service should only reference the name and email fields in the payload. It should not attempt to bind with all fields in the payload. This method of loosely binding fields allows the publisher to evolve the API and add fields to the payload in a backward-compatible manner. Implement application components so that they do not store state internally or share state. Accessing a shared state is a common bottleneck for scalability. Design each application component so that it focuses on compute tasks only.

### [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 351.44-457.66s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=351s
ID: `eddbce1322f0bb96` | Provenance: `whisper_hq`

This approach allows you to use a worker pattern to add or remove additional instances of the component for scalability. Application components should start up quickly to enable efficient scaling and then shut down gracefully when they receive a termination signal. For example, if traffic to your application can vary significantly, you can use Cloud Run for your application and scale capacity based on traffic. The Cloud Run services process the incoming requests but don't store or share state, so they can be shut down easily when traffic is reduced. Data should be persisted in a separate database like Firestore. When accessing services and resources in a distributed system, applications need to be resilient to temporary and long-lasting errors. Resources can sometimes become unavailable due to transient network errors. In this case, applications should implement retry logic with exponential backoff and fail gracefully if the errors persist. Exponential backoff helps ensure that that applications don't make the problem worse by overloading the back end or network. The cloud client libraries retry failed requests automatically. When services are down with long-lasting errors, the application should not generate traffic or waste CPU cycles attempting to retry their request. In this case, applications should implement a circuit breaker and handle the failure gracefully. For errors that are propagated back to the user, consider degrading the application gracefully instead of explicitly displaying the error message. For example, if the recommendation engine is down, consider hiding the recommendation section instead of displaying error messages every time the page is displayed.

## 03. Best practices for cloud application development (2) (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685688, https://www.youtube.com/watch?v=474lGaf7BN8

### [page] Best practices for cloud application development - Best practices for cloud application development (2) | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685688
ID: `a66213e499b3429b` | Provenance: `extracted_page`

# Best practices for cloud application development - Best practices for cloud application development (2) | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685688

Previous

Mark as completed
Next

### [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 0.02-119.12s | https://www.youtube.com/watch?v=474lGaf7BN8&t=0s
ID: `86315b4f2c6b8701` | Provenance: `whisper_hq`

Caching content can improve application performance and lower network latency. Cache application data that is frequently accessed, or that is computationally intensive to calculate each time. When a user requests data, the application component should check the cache first. If data exists in the cache, the application should return the previously cached data. If the data is not in the cache or has expired, the application should retrieve the data from back-end data sources and recompute results. The application should also update the cache with the new value. MemoryStore is Google Cloud's fully managed in-memory service for caching using Redis or Memcached. In addition to caching application data in a cache, you can also use a Content Delivery Network, or CDN, to cache web content. Cloud CDN uses Google's global edge network to serve content closer to users, which accelerates your websites and applications. Static content can be served from cloud storage buckets, services and functions running on Cloud Run, or Compute Engine virtual machine instance groups. Implement API gateways to make backend functionality available to consumer applications. Apigee is a platform for developing and managing APIs. By fronting services with a proxy layer, Apigee acts as a facade for your backend service APIs and provides security, rate limiting, quota, analytics, and more. If you have legacy applications that cannot be refactored and moved to the cloud, consider implementing APIs. Each consumer can then invoke these modern APIs to retrieve information from the backend instead of implementing functionality to communicate by using outdated protocols and disparate interfaces. You can minimize your effort for user administration by delegating identity management.

### [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 119.12-239.41s | https://www.youtube.com/watch?v=474lGaf7BN8&t=119s
ID: `6a26885af9665148` | Provenance: `whisper_hq`

You can delegate user authentication to Google or other external providers like Facebook or GitHub. Identity Platform provides a drop-in, customizable authentication service for users to sign up and sign in. In addition to external providers, Identity Platform supports other authentication methods like email password, SAML, OpenID Connect, and multi-factor authentication. Firebase Authentication with Identity Platform provides backend services, easy-to-use SDKs, and ready-made UI libraries to authenticate users to your app. With Federated Identity Management, you do not need to implement, secure, and scale a proprietary solution for authenticating users. Treat your logs as event streams. Logs constitute a continuous stream of events that keep occurring as long as the application is running. Do not manage log files in your application. Instead, write to an event stream like standard out and let the underlying infrastructure collate all events for later analysis and storage. With this approach, you can set up logs-based metrics and trace requests across different services in your application. Logging by writing to standard out works especially well for serverless compute options like Cloud Run. With Google Cloud Observability, you can set up error reporting, logging, and logs-based metrics, and monitor applications running in a multi-cloud environment. Implement a strong DevOps model with automation by using CI-CD pipelines. Automation helps you increase release velocity and reliability. With a robust CI-CD pipeline, you can test and roll out changes incrementally instead of making large releases with multiple changes. This approach enables you to lower the risk of regressions, debug issues quickly, and roll back to the last stable build if necessary.

### [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 239.41-357.23s | https://www.youtube.com/watch?v=474lGaf7BN8&t=239s
ID: `5d3bbc1130087730` | Provenance: `whisper_hq`

CI is continuous integration, and CD is continuous delivery or continuous deployment. In a continuous integration system, developers commit code changes made in their own feature branch into a shared branch in a code repository. When an update is made, the application build is triggered, and automated testing confirms that the new update hasn't broken existing unit and integration tests. In a continuous delivery system, the code change validated during continuous integration is automatically stored in a code repository. This validated code base is ready to be deployed to production by the operations team. Continuous deployment takes this one step further by automatically deploying the validated changes to production. Only a failed test prevents the change from being deployed to production. Continuous deployment means that changes and fixes are available in production faster. In automated deployments, reduce the work of your operations team. There is no manual process for validating the release to production though, so your application, tests, and CI-CD pipeline must be well designed to prevent issues in production. When you create a CI-CD pipeline in Google Cloud, Cloud Build can detect repository commits, trigger a build, and run unit tests. The build system produces deployment artifacts that can be stored in Artifact Registry. Cloud Deploy can automatically trigger the deployment of builds to test environments or directly to production. You can automatically execute integration, security, and performance tests, and then deploy successful builds to your production environment. When rolling out builds to the production environment, consider performing blue-green deployments or canary testing.

### [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 357.23-425.63s | https://www.youtube.com/watch?v=474lGaf7BN8&t=357s
ID: `a29c9899f051b5c9` | Provenance: `whisper_hq`

These types of deployment strategies help ensure that unexpected issues with the new build do not affect most users. using the Strangler pattern when re-architecting or migrating large applications. In the early phases of migration, you might replace smaller components of the legacy application with newer application components or services. You can incrementally replace more features of the original application with new services. A Strangler facade can receive requests and direct them to the old application or new services. As your implementation evolves, the legacy application is strangled by the new services and no longer required. This approach minimizes risk by allowing you to learn from each service implementation without affecting business-critical operations. The term strangler comes from strangler vines. The vines seed and start growing on the upper branches of fig trees, gradually enveloping the tree. As you create your own applications in the cloud, always consider these best practices. By following best practices of cloud development, you will set up your applications for success.

## 04. Quiz: Best practices for cloud application development (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685689

### [page] Best practices for cloud application development - Quiz: Best practices for cloud application development | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685689
ID: `fca37349dfab7171` | Provenance: `extracted_page`

# Best practices for cloud application development - Quiz: Best practices for cloud application development | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685689

### Quiz: Best practices for cloud application development

Previous

Next

## 05. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685690, https://www.youtube.com/watch?v=lfcdy2CI8iw

### [page] Getting started with Google Cloud development - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685690
ID: `b0bf51c6729b8fa5` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685690

Previous

Mark as completed
Next

### [video_transcript] Video lfcdy2CI8iw
Source: https://www.youtube.com/watch?v=lfcdy2CI8iw
Time: 0.0-44.84s | https://www.youtube.com/watch?v=lfcdy2CI8iw&t=0s
ID: `53d1776da969c1a7` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud, Foundations, Module 2, Getting Started with Google Cloud Development. Google Cloud provides many platforms that you can use to build your applications. Your apps can benefit from many powerful services provided by Google Cloud. In this module, you learn how to access these services for your apps and scripts. You learn about Cloud APIs and the Google Cloud SDK, which let you programmatically include these features in your apps. Cloud client libraries provide an optimized developer experience by using the natural conventions and styles of each supported language. You also learn about cloud code, which will help you develop your Google Cloud applications within integrated development environments.

## 06. Cloud APIs and the Google Cloud SDK (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685691, https://www.youtube.com/watch?v=JUDuV1gUlHY

### [page] Getting started with Google Cloud development - Cloud APIs and the Google Cloud SDK | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685691
ID: `ea94a89be3c6264a` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Cloud APIs and the Google Cloud SDK | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685691

Previous

Mark as completed
Next

### [video_transcript] Video JUDuV1gUlHY
Source: https://www.youtube.com/watch?v=JUDuV1gUlHY
Time: 0.34-80.34s | https://www.youtube.com/watch?v=JUDuV1gUlHY&t=0s
ID: `5fdac37349069f12` | Provenance: `whisper_hq`

Cloud APIs and the Google Cloud SDK are used to interact with Google services. Cloud APIs provide programmatic interfaces to Google Cloud services. You can use a Google Cloud resource or service in your application by calling a corresponding Cloud API. Cloud APIs let you use powerful features like compute, networking, storage, and machine learning in your applications. Cloud APIs can be called by using HTTP requests with JavaScript object notation, or JSON, payloads. They can also be called by using Google Remote Procedure Call, or gRPC, requests. gRPC is an open-source, remote procedure call framework that can be run anywhere and uses an efficient binary request structure. To call Cloud APIs, the caller must supply application credentials. These credentials are validated to ensure that an application is allowed to access your Google Cloud project and resources. The Google Cloud SDK is used to interact with Google Cloud products and services. The SDK features are in two categories, command-line tools and language-specific cloud client libraries. These tools and libraries use cloud APIs to communicate with Google Cloud.

## 07. The Google Cloud CLI (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685692, https://www.youtube.com/watch?v=gesXRyOUwsI

### [page] Getting started with Google Cloud development - The Google Cloud CLI | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685692
ID: `7e4cd420e91cb1d0` | Provenance: `extracted_page`

# Getting started with Google Cloud development - The Google Cloud CLI | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685692

Previous

Mark as completed
Next

### [video_transcript] Video gesXRyOUwsI
Source: https://www.youtube.com/watch?v=gesXRyOUwsI
Time: 0.0-122.86s | https://www.youtube.com/watch?v=gesXRyOUwsI&t=0s
ID: `0b7eea4dadda2712` | Provenance: `whisper_hq`

Next, we look at the Google Cloud CLI. The Google Cloud Command Line Interface, or GCloud CLI, provides tools to manage Google Cloud services from the command line or in automated scripts. These tools provide the functionality of the cloud APIs in an easy-to-use command line interface. They automate the process of sending credentials in the cloud API calls and combine multiple cloud API calls when required to complete a single common task. You can use the G Cloud CLI to perform most tasks allowed by the cloud APIs. For example, you can manage virtual machines or deploy applications to run on Google Cloud. The G Cloud CLI includes many command line tools. For example, G Cloud interacts with Google Cloud services and BQ runs queries and manages data in BigQuery. Other command line tools can be used to manage Kubernetes, emulate Google Cloud services like Firestore or PubSub, cloud, or create infrastructure by using Terraform. The Gcloud CLI tool lets you perform most common tasks on Google Cloud, including creating and managing resources for many services. This example command, gcloud compute instances list, shows the Compute Engine virtual machine instances for your project. The Gcloud CLI tool also lets you manage the Google Cloud CLI tools. The command gcloud components list describes each of the CLI components. Each component is listed as not installed, update available, or installed at the latest version. To install a component at the current CLI version, use the gcloud components install command. For example, to install the Kubernetes Cluster Manager kubectl, you'd run the command gcloud components install kubectl. You can update your version of the Google Cloud CLI with the command gcloud components update. Next, we discuss the G Cloud and BQ CLI tools.

### [video_transcript] Video gesXRyOUwsI
Source: https://www.youtube.com/watch?v=gesXRyOUwsI
Time: 122.86-186.04s | https://www.youtube.com/watch?v=gesXRyOUwsI&t=122s
ID: `a1a0473dc767bb8e` | Provenance: `whisper_hq`

Cloud Storage provides reliable, secure, and highly performant object storage. G Cloud Storage can be used to create and manage buckets and objects. G Cloud Storage buckets creates, lists, deletes, and manages access control lists for buckets. gcloud-storage-objects manages objects and their access control lists. Other gcloud-storage commands can be used to copy, move, list, and delete objects. This gcloud-storage-cp command example copies a file from your local machine into a cloud storage bucket. BQ is a command line tool for BigQuery. Google Cloud serverless, highly scalable, cost-effective data warehouse. BQ can be used to manage datasets, tables, and other BigQuery entities, but its primary purpose is running queries. This example query searches for all occurrences of a word in a sample public dataset that contains the complete word index of of Shakespeare's works.

## 08. Cloud Client Libraries (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685693, https://www.youtube.com/watch?v=CTBZ7xiCdsQ

### [page] Getting started with Google Cloud development - Cloud Client Libraries | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685693
ID: `fb7cd3ee9a686773` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Cloud Client Libraries | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685693

Previous

Mark as completed
Next

### [video_transcript] Video CTBZ7xiCdsQ
Source: https://www.youtube.com/watch?v=CTBZ7xiCdsQ
Time: 0.0-106.18s | https://www.youtube.com/watch?v=CTBZ7xiCdsQ&t=0s
ID: `5e2d7320f1c45e4e` | Provenance: `whisper_hq`

Next, we discuss the cloud client libraries. Using a cloud client library is easier than making direct API calls. The cloud client libraries are the recommended method for accessing Google Cloud resources from your applications. The cloud client libraries provide an optimized developer experience by handling low-level communication with the server, including authentication. They also provide retry logic for transient network failures. These libraries use the natural conventions and style for each of the supported languages. Many libraries also give you performance benefits by automatically calling the gRPC Cloud APIs. Cloud client libraries are available for many of the most popular programming languages. Supported languages include Python, Node.js, Java, Go, PHP, Ruby, C++, and the .NET languages including C Sharp. If your application uses any of these languages, you will probably want to use corresponding cloud client library. Here's an example of using the Python cloud client library to create a cloud storage bucket. Every package provides a client that interacts with an API. Your application runs with a particular identity, which is typically a service account. This example imports the cloud storage client library, instantiates the client by using the default credentials provided by the service account, and creates a cloud bucket. The cloud Cloud Client Libraries let you easily manage your Google Cloud resources by using the natural style of the language you have chosen. You can download and install the Google Cloud SDK on Linux, Mac OS, and Windows. The Google Cloud SDK is initialized by running gcloud init. After it's initialized, you can immediately start using the Google Cloud SDK.

### [video_transcript] Video CTBZ7xiCdsQ
Source: https://www.youtube.com/watch?v=CTBZ7xiCdsQ
Time: 106.18-118.9s | https://www.youtube.com/watch?v=CTBZ7xiCdsQ&t=106s
ID: `8c985e1c804840c8` | Provenance: `whisper_hq`

You can install and manage SDK components and use the gcloud-cli-interactive shell, which which provides prompt completion and suggests command options. You can also script gcloud CLI commands to automate your processes.

## 09. Cloud Shell and Cloud Code (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685694, https://www.youtube.com/watch?v=uHDJwxtIB1g

### [page] Getting started with Google Cloud development - Cloud Shell and Cloud Code | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685694
ID: `96fcc7135260aa5b` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Cloud Shell and Cloud Code | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685694

Previous

Mark as completed
Next

### [video_transcript] Video uHDJwxtIB1g
Source: https://www.youtube.com/watch?v=uHDJwxtIB1g
Time: 0.0-112.36s | https://www.youtube.com/watch?v=uHDJwxtIB1g&t=0s
ID: `de764cf02e4516ab` | Provenance: `whisper_hq`

Finally, we look at Cloud Shell and Cloud Code. Cloud Shell is a free admin machine with browser-based command line access that is used from the Google Cloud console. It provides you with a temporary virtual machine instance that has five gigabytes of persistent disk storage. When you start Cloud Shell, it provisions a compute engine virtual machine that runs a Debian-based Linux operating system. Cloud Shell instances are provisioned on a per-user, per-session basis. The instances persist only while your Cloud Shell session is active and terminate after an hour of inactivity. When a new instance needs to be provisioned, it retains the persistent disk that was used with the previous instance. The Google Cloud SDK comes pre-installed in Cloud Shell with built-in authorization to your Google Cloud projects and resources. Cloud Shell comes with a built-in code editor based on Thea that you can use to browse directories and view and edit files within your VM. You can use Cloud Code to help you develop your cloud applications in your favorite integrated development environment or IDE. Cloud Code is a set of IDE plugins that make it easier to create, deploy, and debug cloud applications for Google Cloud. Cloud Code is available for the Cloud Shell Editor, Visual Studio Code, and the JetBrains IDEs which include IntelliJ for Java and PyCharm for Python development. Cloud Code streamlines common workflows within the IDE by merging non-trivial tasks into a simple user interface inside your IDE. Cloud Code integrates with Secret Manager, which is Google Cloud's service for securely storing passwords, keys, certificates, and other sensitive data. This integration lets you manage your sensitive data within the IDE. You can also manage cloud APIs from the IDE.

### [video_transcript] Video uHDJwxtIB1g
Source: https://www.youtube.com/watch?v=uHDJwxtIB1g
Time: 112.36-223.76s | https://www.youtube.com/watch?v=uHDJwxtIB1g&t=112s
ID: `301501b685fb2ac1` | Provenance: `whisper_hq`

You can browse the available cloud APIs and see Cloud Client Library documentation specific to your programming language. You can also find and copy code samples that use the cloud APIs. Cloud Code for Kubernetes lets you develop your Kubernetes application in your IDE. You can run and debug your applications in a local cluster or on Google Kubernetes Engine or GKE. Cloud Code's Kubernetes Explorer provides you with an easy way to visualize and manage your Kubernetes resources within the IDE. You don't need to remember the associated CLI commands. For example, you can right-click on a pod and stream its logs or open an interactive terminal. If you have developed or deployed Kubernetes applications, you know that YAML configuration files for Kubernetes can be complex and require detailed schemas. Cloud Code's YAML authoring assistance simplifies the process of creating and editing these configuration files by providing autocomplete and inline documentation. Cloud Code also works with Cloud Run. Google Cloud's fully managed serverless product with auto-scaling that scales down to zero. You can use Cloud Code to develop your Cloud Run service and then use the Cloud Run emulator to run and debug it locally. When you're ready to deploy your service, you can deploy it from the IDE. You can also use Cloud Run Explorer to manage your Cloud Run services from the IDE. The gcloud CLI includes local emulators for several of the Google Cloud services that you can use in your applications. you can use the gcloud beta emulators command to install and manage emulators. You do not need to change your application code when you switch between using a local emulator and the Google Cloud Service. When you set specified environment variables, cloud client libraries used by your application

### [video_transcript] Video uHDJwxtIB1g
Source: https://www.youtube.com/watch?v=uHDJwxtIB1g
Time: 223.76-313.96s | https://www.youtube.com/watch?v=uHDJwxtIB1g&t=223s
ID: `17922c43f551ca68` | Provenance: `whisper_hq`

will automatically connect to the local emulator instead of the Google Cloud Service. The local emulators let you develop your code without requiring a connection to the corresponding services, and you will not consume project resources. Local emulators are currently available for Bigtable, Firestore, Firestore in Datastore mode, PubSub, and Spanner. Cloud Workstations provides fully managed and secure cloud-based development environments for Google Cloud. Instead of requiring your developers to install software and run setup scripts, you can create a workstation configuration that specifies your environment in a reproducible way. Developers can access fast and consistent development environments anytime and anywhere using a browser, SSH, or a local IDE. Cloud Workstations supports any code editors and applications that can be run in a container. IT admins can easily provision, scale, manage, and secure cloud development environments for all developers on the team. Environments are consistent, no matter where the developers are located or what type of computer and network they use. Cloud Workstations runs on ephemeral compute engine VMs and can be started or stopped on demand or when the IDE is idle to improve cost savings. The IDE runs on customer-owned VMs and persistent disks inside the customer VPC, ensuring that the developer machines and code are secure.

## 10. Quiz: Getting started with Google Cloud development (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685695

### [page] Getting started with Google Cloud development - Quiz: Getting started with Google Cloud development | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685695
ID: `c7343c2f7eaa47b1` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Quiz: Getting started with Google Cloud development | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685695

### Quiz: Getting started with Google Cloud development

Previous

Next

## 11. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685696, https://www.youtube.com/watch?v=3JGqkGi6am8

### [page] Getting started with Google Cloud development - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685696
ID: `02aaa731f0cd4e8e` | Provenance: `extracted_page`

# Getting started with Google Cloud development - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685696

Previous

Mark as completed
Next

### [video_transcript] Video 3JGqkGi6am8
Source: https://www.youtube.com/watch?v=3JGqkGi6am8
Time: 0.0-34.0s | https://www.youtube.com/watch?v=3JGqkGi6am8&t=0s
ID: `bf1cc1ea11679cf2` | Provenance: `whisper_hq`

To summarize, here's what we learned in this module. The Google Cloud APIs provide programmatic interfaces to Google Cloud services. The Google Cloud SDK provides a simpler interface when used in scripts or on the command line. When you're ready to write your application, use the Cloud Client Libraries for your chosen programming language to interact with Google Cloud services. Cloud Shell provides a free virtual machine that can be used to manage your Google Cloud projects and resources. Use cloud code to develop your applications in your favorite IDE.

## 12. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685697, https://www.youtube.com/watch?v=KpuPqefnlRY

### [page] Data storage options - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685697
ID: `394c65e0573c50eb` | Provenance: `extracted_page`

# Data storage options - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685697

Previous

Mark as completed
Next

### [video_transcript] Video KpuPqefnlRY
Source: https://www.youtube.com/watch?v=KpuPqefnlRY
Time: 0.0-59.34s | https://www.youtube.com/watch?v=KpuPqefnlRY&t=0s
ID: `52e133d82d4f0390` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud, Foundations, Module 3, Overview of Data Storage Options. Applications can have various types of data. For example, if your application is a social image sharing site, you have to store image files, high volumes of user messages, and transactional data. You generally need to cache frequently accessed data, and you want to collect, query, and analyze all the data to gather business intelligence about your users and product usage patterns. Google Cloud offers managed services that you can use for each type of data. In this module, you learn about services such as Cloud Storage, Firestore, Bigtable, Cloud SQL, Spanner, and BigQuery. You learn the ideal use cases for each data storage option, as well as use cases for which the option might not be suitable. This knowledge helps you choose the data storage option that meets specific use cases in your applications.

## 13. Cloud Storage and databases (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685698, https://www.youtube.com/watch?v=OxXu8C9PM7M

### [page] Data storage options - Cloud Storage and databases | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685698
ID: `04e41802b9d814c0` | Provenance: `extracted_page`

# Data storage options - Cloud Storage and databases | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685698

Previous

Mark as completed
Next

### [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 0.0-118.1s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=0s
ID: `f3e48c8da5e497fb` | Provenance: `whisper_hq`

First, we look at the different managed storage services that might be useful in your applications. You have a full range of cost-effective storage services to choose from when developing with Google Cloud. No one size fits all, and your choice of storage and database solutions will depend on your application and workload. Cloud Storage is a unified object storage that lets you serve, analyze, and archive data anywhere in the world. Objects are accessed by using HTTP requests, including ranged GETs to retrieve portions of the data. The only key is the object name. There is object metadata, but the object itself is treated as unstructured bytes. The scale of the system allows for serving large static content and accepting user-uploaded content including videos, photos, and files. Objects can be up to 5 terabytes each. Cloud Storage is built for availability, durability, scalability, and consistency. It's an ideal solution for hosting static websites and storing images, videos, objects, and blobs, and any unstructured data. Firestore is a fast, fully managed, serverless, NoSQL document database built for automatic scaling, high performance, and ease of application development. Firestore provides features such as a strongly consistent storage layer, a hierarchical collection and document-based data model, real-time updates and offline features, and mobile and web client libraries. Firestore is built to scale and takes advantage of Google Cloud's powerful infrastructure with automatic scaling in response to your application's load. Firestore is an excellent choice for mobile and web apps, especially those that require flexible data storage or have external user accounts. The data model for Firestore supports flexible, hierarchical data structures.

### [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 118.1-236.34s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=118s
ID: `9eb2cab90b92f94d` | Provenance: `whisper_hq`

Store your data in documents, organized into collections. Documents can contain complex nested objects in addition to sub-collections. Bigtable is a high-performance NoSQL database service. It's a sparsely populated table that can scale to billions of rows and thousands of columns. Bigtable can store terabytes to petabytes of data. Bigtable is built for fast key-value lookup and supports consistent sub-10 millisecond latency. Due to the fast lookup and write speed of Bigtable, it's great for storing user behavior. Bigtable is ideal for operational and analytical applications and is ideal for storing large amounts of single-keyed data and performing MapReduce operations. Bigtable offers seamless scaling. Changes to the deployment configuration are immediate, so there's no downtime during reconfiguration. Bigtable supports the open-source industry standard HBase API. Cloud SQL is Google Cloud's managed relational database service. With Cloud SQL, Google manages replication, failover, and backups of your databases, so you can focus on your MySQL, PostgreSQL, or SQL Server compatible applications. Cloud SQL lets you easily configure replication and backups to protect your data. You can replicate a primary instance to one or more read replicas. A read replica is a copy of the primary that reflects changes to the primary instance in almost real time. You can enable automatic failover failover to make your database highly available. The Cloud SQL Auth Proxy works by having a local client called the proxy running in the local environment. An application communicates with the proxy by using the standard database protocol for your database. The proxy uses a secure tunnel to communicate with its companion process running on the server.

### [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 236.34-366.16s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=236s
ID: `817aadb146567314` | Provenance: `whisper_hq`

Cloud SQL Auth Proxy provides secure access to your Cloud SQL instances without you having to configure allowed IP addresses, or SSL. Cloud SQL is ideal for web frameworks, applications requiring structured data, and online transaction processing, or OLTP, workloads. It is ideal for applications using MySQL, PostgreSQL, or SQL Server, with minimal refactoring required for migration to Google Cloud. LOADB is a fully managed, high performance PostgreSQL database service from Google Cloud. It combines the best of Google with PostgreSQL. Historically, a PostgreSQL database runs on a single VM with an attached disk. Scaling this type of architecture is difficult. With AlloyDB, Google separates the compute and storage for the database. Google databases like Bigtable and Spanner have traditionally used the same approach, allowing them to scale extremely well. AlloyDB gains the same benefits, allowing the database to scale while maintaining high performance for both reads and writes. AlloyDB is four times faster than standard PostgreSQL for transactional workloads. The columnar engine of AlloyDB results in a hundred times faster performance than standard PostgreSQL for analytical queries with zero impact on performance when running business intelligence reporting and hybrid transactional and analytical processing workloads. AlloyDB has full PostgreSQL compatibility and high availability with automatic scaling. Google manages replication, failover, and backups of your databases, so you can focus on your applications. The AlloyDB auth proxy, which is similar to the Cloud SQL auth proxy, provides secure access to the database without having to configure allowed IP addresses or SSL certificates. LADB is ideal for applications requiring high performance and PostgreSQL compatibility.

### [video_transcript] Video OxXu8C9PM7M
Source: https://www.youtube.com/watch?v=OxXu8C9PM7M
Time: 366.16-415.22s | https://www.youtube.com/watch?v=OxXu8C9PM7M&t=366s
ID: `e374854d5d5bade7` | Provenance: `whisper_hq`

The predictable and high performance is perfect for applications that want to perform a mix of transactional and analytical processing. Spanner is Google Cloud's fully managed relational database service that offers both strong consistency and horizontal scalability. It's designed for mission-critical online Transactional Processing, or OLTP, applications. Spanner provides automatic, synchronous replication for high availability. Spanner is built for multi-region replication and offers one of the highest SLAs in the industry, 99.999%. Spanner is ideal for applications with relational, structured, and semi-structured data that require high availability, strong consistency, and transactional reads and writes.

## 14. BigQuery, Memorystore, and product comparisons (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685699, https://www.youtube.com/watch?v=7rN7tRJTSZQ

### [page] Data storage options - BigQuery, Memorystore, and product comparisons | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685699
ID: `948dfd52e3e20c29` | Provenance: `extracted_page`

# Data storage options - BigQuery, Memorystore, and product comparisons | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685699

Previous

Mark as completed
Next

### [video_transcript] Video 7rN7tRJTSZQ
Source: https://www.youtube.com/watch?v=7rN7tRJTSZQ
Time: 0.0-109.92s | https://www.youtube.com/watch?v=7rN7tRJTSZQ&t=0s
ID: `f437c9ba3a607d47` | Provenance: `whisper_hq`

Next, we look at BigQuery and Memorystore, and then compare the storage services. BigQuery is a fully managed, serverless enterprise data warehouse for analytics. BigQuery has built-in features like machine learning, geospatial analysis, and business intelligence. BigQuery can scan terabytes in seconds and petabytes in minutes. It's a great solution for online analytical processing, or OLAP workloads, for big data exploration and processing and for reporting with business intelligence tools applications that you run on google cloud can achieve high levels of performance by using either redis or memcached without the burden of managing complex deployments memory store supports both of these highly scalable available and secure open source caching engines and is fully protocol compatible with each engine memory store is ideal for scalable web applications gaming and stream processing where a distributed in-memory data store allows for fast real-time access or processing of data as a fully managed service provisioning replication failover and patching are all automated you can also monitor instances and set up alerts with cloud monitoring memory store can be protected from the internet by using vpc networks and internal ip addresses memory store also integrates with identity and access Management or IAM. Here are the Google Cloud storage options at a glance. To choose the right storage option for your application, it's important to understand what a product is and isn't ideal for by design. This slide includes a simple description of the products and use cases that are ideal for each product. Use cases that are not ideal for each product are also listed. Other considerations for choosing a storage option for your application include read-write latency,

### [video_transcript] Video 7rN7tRJTSZQ
Source: https://www.youtube.com/watch?v=7rN7tRJTSZQ
Time: 109.92-134.4s | https://www.youtube.com/watch?v=7rN7tRJTSZQ&t=109s
ID: `f0f7c300dfb81747` | Provenance: `whisper_hq`

typical size of your data, and storage type. When you're designing the database needs of your applications, remember that you are not limited to a single database. Choose the database that is most suitable for each use case. Size limits are per database, so you can exceed the size limits shown here by splitting your data into multiple databases. Refer to the table or Google Cloud documentation to identify the best storage option for your application.

## 15. Lab overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685700, https://www.youtube.com/watch?v=Tvmq2U2nOKI

### [page] Data storage options - Lab overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685700
ID: `36b5b5afdc1b8da6` | Provenance: `extracted_page`

# Data storage options - Lab overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685700

Previous

Mark as completed
Next

### [video_transcript] Video Tvmq2U2nOKI
Source: https://www.youtube.com/watch?v=Tvmq2U2nOKI
Time: 0.08-29.84s | https://www.youtube.com/watch?v=Tvmq2U2nOKI&t=0s
ID: `3c3e9bd7aded9313` | Provenance: `whisper_hq`

In this lab, storing application data in Firestore and Cloud Storage, you create a bookshelf application written in Python. You update the application to use cloud client libraries to store book data in a Firestore database. You also use cloud client libraries to upload book cover images to a cloud storage bucket.

## 16. Developing Applications with Google Cloud: Storing Application Data (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/874/labs/685701

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `eb3c5c089a6b23c3` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/874/labs/685701

#### Checkpoints

Create and test a simple Python Flask web application

Check my progress

/ 30

Use Firestore for the books database

Check my progress

/ 30

Use Cloud Storage for book covers

Check my progress

/ 40

Create and test a simple Python Flask web application

Check my progress

/ 30

Use Firestore for the books database

Check my progress

/ 30

Use Cloud Storage for book covers

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Cloud Client Libraries](https://cloud.google.com/apis/docs/client-libraries-explained) are the recommended method for calling Google Cloud APIs from your applications. Cloud Client Libraries use the natural conventions and style of the programming language that you're using for your application. Cloud Client Libraries handle low-level communication with the server, including authentication and retry logic.

[Firestore](https://cloud.google.com/firestore/docs/) is a fast, fully managed, serverless, NoSQL document database built for automatic scaling, high performance, and ease of application development.

[Cloud Storage](https://cloud.google.com/storage/docs/) is a unified object storage that lets you serve, analyze, and archive data anywhere in the world.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `252f7c29afde615c` | Provenance: `extracted_page`

In this lab, you create a [Python](https://www.python.org/) application that manages a list of books. You're able to add, edit, and delete books, collecting data like author, title, and description. The initial application stores the data in an in-memory Python dictionary, which causes all books to be lost when the application crashes.

You modify this application to store all the book data in Firestore, and then add the ability to store a cover image for a book, which you persist in Cloud Storage.

### What you will learn

In this lab, you learn to:

- Create a simple Python [Flask](https://flask.palletsprojects.com/) web application.
- Create a Firestore database to store application data.
- Create a Cloud Storage bucket for storing images for use in the application.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `f363b3ca4ecab6e8` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `35f949aac7118847` | Provenance: `extracted_page`

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Create and test a simple Python Flask web application

In this task, you create and test a Python application used to store a list of books.

**Note:** For most languages, indentation is used to make code more readable. Python uses indentation to indicate a block of code, so indentation must be correct. The number of spaces used for indentation must be consistent. Mixing space and tabs for indentation can also cause issues. **This lab uses four spaces for Python indentation.**

### Confirm that Cloud Shell is authorized

1. To confirm that Cloud Shell is authorized, in Cloud Shell, run the following command:

gcloud auth list
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the app directory

To create the app directory, run the following command:

mkdir ~/bookshelf

The application files are created in the `~/bookshelf` directory.

### Specify and install the requirements

A Python requirements file is a simple text file that lists the dependencies required by your project. To start, there are three modules we need in our requirements file.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `8d36ebadcd6a359a` | Provenance: `extracted_page`

Our app is written with [Flask](https://pythonbasics.org/what-is-flask-python/), a web framework module that makes it simple to design web applications by using Python. We run the application by using [Gunicorn](https://gunicorn.org/), a Python HTTP server that runs on Linux. Finally, [Cloud Logging](https://cloud.google.com/logging) is used to log information from our application.

1. To create the **requirements** file, run the following command:

cat > ~/bookshelf/requirements.txt <<EOF
   Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   EOF

The *requirements.txt* file specifies the versions of Flask, Gunicorn, and the Google Cloud logger that are used by the application.
2. To install the selected versions of the dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

[pip](https://pypi.org/project/pip/) is the package installer for Python. This `pip3` command installs the packages specified in the *requirements.txt* file for use with Python version 3.

### Create the books database implementation

1. To create the *books database* code, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `446713a5b7c3511e` | Provenance: `extracted_page`

cat > ~/bookshelf/booksdb.py <<EOF
   db = {} # global in-memory python dictionary, key should always be a string
   next\_id = 1 # next book ID to use
   def get\_next\_id():
   """
   Return the next ID. Automatically increments when retrieving one.
   """
   global next\_id
   id = next\_id
   #next ID is 1 higher
   next\_id = next\_id + 1
   #return a string version of the ID
   return str(id)
   def read(book\_id):
   """
   Return the details for a single book.
   """
   #retrieve a book from the database by ID
   data = db[str(book\_id)]
   return data
   def create(data):
   """
   Create a new book and return the book details.
   """
   #get a new ID for the book
   book\_id = get\_next\_id()
   #set the ID in the book data
   data['id'] = book\_id
   #store book in database
   db[book\_id] = data
   return data
   def update(data, book\_id):
   """
   Update an existing book, and return the updated book's details.
   """
   #book ID should always be a string
   book\_id\_str = str(book\_id)
   #add ID to the book data
   data['id'] = book\_id\_str
   #update book in the database
   db[book\_id\_str] = data
   return data
   def delete(book\_id):
   """
   Delete a book in the database.
   """
   #remove book from database
   del db[str(book\_id)]
   #no return required
   def list():
   """
   Return a list of all books in the database.
   """
   #empty list of books
   books = []
   #retrieve each item in database and add to the list
   for k in db:
   books.append(db[k])
   #return the list
   return books
   EOF

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `938b4548f5444014` | Provenance: `extracted_page`

Books are being stored in a Python [dictionary](https://docs.python.org/3/tutorial/datastructures.html#dictionaries), which is a data structure for storing key-value pairs. The key must be unique, so the `get_next_id()` function creates a new ID each time it's called.

The `read(book_id)` function retrieves the item corresponding to the provided book\_id.

The `create(data)` function adds the book to the database by getting a new ID, storing that ID in the data for the book, and then storing the data entry in the dictionary.

The `update(data, book_id)` function updates the book in the database by storing the provided ID in the data for the book, and then storing the data entry in the dictionary.

The `delete(book_id)` function removes the entry in the database with the provided book\_id key.

The `list()` function returns a Python list that contains each book in the database. It retrieves this list by looping through the dictionary and retrieving each item. Each item stores its ID by using the `id` key.

### Create the HTML template files

[Templates](https://flask.palletsprojects.com/en/stable/tutorial/templates/) are files that contain both static data and placeholders for dynamic data. You render a template to produce a final HTML file.

1. To create the *base template*, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `f6c80343d0c91b6b` | Provenance: `extracted_page`

mkdir ~/bookshelf/templates
   cat > ~/bookshelf/templates/base.html <<EOF
   <!DOCTYPE html>
   <html lang="en">
   <head>
   <title>Bookshelf</title>
   <meta charset="utf-8">
   <meta name="viewport" content="width=device-width, initial-scale=1">
   <link rel="stylesheet" href="//maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
   </head>
   <body>
   <div class="navbar navbar-default">
   <div class="container">
   <div class="navbar-header">
   <div class="navbar-brand">Bookshelf</div>
   </div>
   <ul class="nav navbar-nav">
   <li><a href="/">Books</a></li>
   </ul>
   </div>
   </div>
   <div class="container">
   {% block content %}{% endblock %}
   </div>
   </body>
   </html>
   EOF

Each page in the application has the same basic layout with a different body. Each of the three main templates (list, view, form) extends this base template by specifying the content to go in the center of the page.
2. To create the *list template*, run the following command:

cat > ~/bookshelf/templates/list.html <<EOF
   {% extends "base.html" %}
   {% block content %}
   <h3>Books</h3>
   <a href="/books/add" class="btn btn-success btn-sm">
   <i class="glyphicon glyphicon-plus"></i>
   Add book
   </a>
   {% for book in books %}
   <div class="media">
   <a href="/books/{{book.id}}">
   <div class="media-body">
   <h4>{{book.title}}</h4>
   <p>{{book.author}}</p>
   </div>
   </a>
   </div>
   {% else %}
   <p>No books found</p>
   {% endfor %}
   {% endblock %}
   EOF

The list template loops through the list of books sent to the template and displays the title, author, and link for each book, with the link that takes the user to the view page for that book.
3. To create the *view template*, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `8e88840c5d34eedf` | Provenance: `extracted_page`

cat > ~/bookshelf/templates/view.html <<EOF
   {% extends "base.html" %}
   {% block content %}
   <h3>Book</h3>
   <div class="btn-group">
   <a href="/books/{{book.id}}/edit" class="btn btn-primary btn-sm">
   <i class="glyphicon glyphicon-edit"></i>
   Edit book
   </a>
   <a href="/books/{{book.id}}/delete" class="btn btn-danger btn-sm">
   <i class="glyphicon glyphicon-trash"></i>
   Delete book
   </a>
   </div>
   <div class="media">
   <div class="media-body">
   <h4 class="book-title">
   {{book.title}}
   <small>{{book.publishedDate}}</small>
   </h4>
   <h5 class="book-author">By {{book.author|default('Unknown', True)}}</h5>
   <p class="book-description">{{book.description}}</p>
   </div>
   </div>
   {% endblock %}
   EOF

The view template shows the book details: the title, author, date published, and description. It also provides two buttons: one to edit the book (sending the user to the form template), and one to delete the book (which deletes the book and sends the user back to the book list).
4. To create the *form template*, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `fd731faaefe7fcb3` | Provenance: `extracted_page`

cat > ~/bookshelf/templates/form.html <<EOF
   {# [START form] #}
   {% extends "base.html" %}
   {% block content %}
   <h3>{{action}} book</h3>
   <form method="POST" enctype="multipart/form-data">
   <div class="form-group">
   <label for="title">Title</label>
   <input type="text" name="title" id="title" value="{{book.title}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="author">Author</label>
   <input type="text" name="author" id="author" value="{{book.author}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="publishedDate">Date Published</label>
   <input type="text" name="publishedDate" id="publishedDate" value="{{book.publishedDate}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="description">Description</label>
   <textarea name="description" id="description" class="form-control">{{book.description}}</textarea>
   </div>
   <button type="submit" class="btn btn-success">Save</button>
   </form>
   {% endblock %}
   {# [END form] #}
   EOF

The form template serves two purposes. When updating a book, the template displays the current book details in editable boxes. When the *Save* button is clicked, the updated form fields are saved into the database.

When creating a new book, the book details boxes start empty. When the *Save* button is clicked, the book data is saved into the database as a new book.

### Create the main code file

1. To create the *main code* file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `ef667cb1d5a6e26d` | Provenance: `extracted_page`

cat > ~/bookshelf/main.py <<EOF
   from flask import current\_app, Flask, redirect, render\_template
   from flask import request, url\_for
   import logging
   from google.cloud import logging as cloud\_logging
   import booksdb
   app = Flask(\_\_name\_\_)
   app.config.update(
   SECRET\_KEY='secret', # don't store SECRET\_KEY in code in a production app
   MAX\_CONTENT\_LENGTH=8 \* 1024 \* 1024,
   )
   app.debug = True
   app.testing = False
   #configure logging
   if not app.testing:
   logging.basicConfig(level=logging.INFO)
   #attach a Cloud Logging handler to the root logger
   client = cloud\_logging.Client()
   client.setup\_logging()
   def log\_request(req):
   """
   Log request
   """
   current\_app.logger.info('REQ: {0} {1}'.format(req.method, req.url))
   @app.route('/')
   def list():
   """
   Display all books.
   """
   log\_request(request)
   #get list of books
   books = booksdb.list()
   #render list of books
   return render\_template('list.html', books=books)
   @app.route('/books/<book\_id>')
   def view(book\_id):
   """
   View the details of a specified book.
   """
   log\_request(request)
   #retrieve a specific book
   book = booksdb.read(book\_id)
   #render book details
   return render\_template('view.html', book=book)
   @app.route('/books/add', methods=['GET', 'POST'])
   def add():
   """
   If GET, show the form to collect details of a new book.
   If POST, create the new book based on the specified form.
   """
   log\_request(request)
   #Save details if form was posted
   if request.method == 'POST':
   #get book details from form
   data = request.form.to\_dict(flat=True)
   #add book
   book = booksdb.create(data)
   #render book details
   return redirect(url\_for('.view', book\_id=book['id']))
   #render form to add

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `152932d783060369` | Provenance: `extracted_page`

book
   return render\_template('form.html', action='Add', book={})
   @app.route('/books/<book\_id>/edit', methods=['GET', 'POST'])
   def edit(book\_id):
   """
   If GET, show the form to collect updated details for a book.
   If POST, update the book based on the specified form.
   """
   log\_request(request)
   #read existing book details
   book = booksdb.read(book\_id)
   #Save details if form was posted
   if request.method == 'POST':
   #get book details from form
   data = request.form.to\_dict(flat=True)
   #update book
   book = booksdb.update(data, book\_id)
   #render book details
   return redirect(url\_for('.view', book\_id=book['id']))
   #render form to update book
   return render\_template('form.html', action='Edit', book=book)
   @app.route('/books/<book\_id>/delete')
   def delete(book\_id):
   """
   Delete the specified book and return to the book list.
   """
   log\_request(request)
   #delete book
   booksdb.delete(book\_id)
   #render list of remaining books
   return redirect(url\_for('.list'))
   #this is only used when running locally
   if \_\_name\_\_ == '\_\_main\_\_':
   app.run(host='127.0.0.1', port=8080, debug=True)
   EOF

*main.py* is the entry point for the application. The file implements the Flask application, which specifies the web URL routing, renders the templates, and manages the book database. Feel free to examine the code, which is well commented.

### Try the application

1. To check the contents of the bookshelf directory, run the following command:

cd ~
   ls -R bookshelf

You should see a list that contains two Python files, a requirements file, and four template files:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `b1b0b0a10fc33fca` | Provenance: `extracted_page`

bookshelf:
   booksdb.py main.py requirements.txt templates
   bookshelf/templates:
   base.html form.html list.html view.html
2. To run the Gunicorn HTTP server, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully created the files, the application should now be hosted on port 8080.
3. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. This is the root URL, which displays a list of all existing books. There are no books yet.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
4. In the application tab, click **+Add book**.
5. Enter a title, author, date, and description for a book, real or imaginary, and then click **Save**.

You're returned to the view page, and your book details are shown. You can edit or delete your book by clicking the appropriate button.
6. At the top of the page, click **Books**.

You're returned to the view page, and any books you have added are shown in the list.

You can navigate the application to add, edit, or delete books if you want.
7. In Cloud Shell, to quit the application, enter `CTRL-C`.

To verify the objective, click **Check my progress**.
Create and test a simple Python Flask web application

## Task 2. Use Firestore for the books database

In this task, you use a Firestore database to store the book data.

The application currently uses an in-memory Python dictionary. The books are lost whenever the app exits or crashes. A better solution is to use Firestore for the persistent database.

### Create the Firestore database

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `5b31913b0abc5518` | Provenance: `extracted_page`

1. From **Navigation menu** (), navigate to **View All Products > Databases > Firestore**.
2. Click **Create a Firestore database**.
3. Enter **instance-db** as the **Database ID**.
4. Select **Enterprise Edition**.
5. In **Configuration options**, select **Firestore in Native mode**.
6. For **Location type**, click **Region**.

You should **not** use a **Multi-Region** for Firestore in this lab.
7. For **Region**, select , and then click **Create Database**.

**Note:** The exact region  should be selected for the location. If you don't see this region in the dropdown list, check that you have correctly selected **Region**, not Multi-Region, for the **Location Type**.

If there are no regions in the dropdown list, cancel and return to the previous page, and then try the database creation process again.

Creating the database might take a few minutes. Collections in Firestore are automatically created when you add a document to a collection, so you don't need to create a book collection right now.

Creating the Firestore database causes the Firestore API to be enabled.

### Modify the application to require the Python client for Firestore

The [Python client for the Firestore API](https://cloud.google.com/python/docs/reference/firestore/latest) is used to access Firestore data from your applications. This client's package name is *google-cloud-firestore*, and the version to use is *2.21.0*.

1. Modify the application to require version *2.21.0* of the *google-cloud-firestore* package.

**Note:** You can use any file editor you'd like, including nano, vi, and the Cloud Code editor.

2. To install the updated dependency, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Modify the application to store book data in Firestore

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `8ec7a014fe43d465` | Provenance: `extracted_page`

Now that the application requires the *google-cloud-firestore* package, you can use it in the books database implementation.

With Firestore, the book data is stored in the Firestore database. If your data had a guaranteed unique field that could be used as an ID, you might choose to use that as the ID in Firestore. In this case, the data you're using doesn't have a unique field. Firestore can automatically create the ID for you when you create a new book.

Here's an example of how the Firestore client is used:

from google.cloud import firestore
#get the client
db = firestore.Client(database="instance-db")
#create a new document
data = {"name": "Sue", "role": "treasurer"}
member\_ref = db.collection("members").document()
member\_ref.set(data)
member\_id = member\_ref.get().id
#retrieve a document
member\_ref = db.collection("members").document(member\_id)
member = member\_ref.get()
if member.exists:
print(f"Document data: {member.to\_dict()}")
else:
print("Member not found.")
#update a document
new\_data = {"name": "Sue", "role": "president"}
member\_ref = db.Collection("members").document(member\_id)
member\_ref.set(new\_data)
#get all documents in order
members = db.collection("members").order\_by("name").stream()
for member in members:
print(f"{member.id} => {member.to\_dict()}")
#delete a member
member\_ref = db.Collection("members").document(member\_id)
member\_ref.delete()

Next, you modify the books database implementation to use Firestore.

**Note:** Remember, four spaces should be used for Python indentation.

The current implementation uses a global variable named `db`, which is an in-memory Python dictionary. It also uses the variable `next_id` and the function `get_next_id()`, which creates the IDs for items stored in the dictionary.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `62380abf993c8202` | Provenance: `extracted_page`

Firestore manages the creation of IDs for you. Use a collection named `books`. You must add the created ID to the Python dictionary that contains the details of a book before you return it to the caller.

**Note:** The hints hide the code changes you need to make. You can try to write the code yourself, or click the hint buttons to get the code to add.

1. In a file editor, open the file `~/bookshelf/booksdb.py`.
2. *Remove* the following lines from the file:

db = {} # global in-memory python dictionary, key should always be a string
   next\_id = 1 # next book ID to use
   def get\_next\_id():
   """
   Return the next ID. Automatically increments when retrieving one.
   """
   global next\_id
   id = next\_id
   #next ID is 1 higher
   next\_id = next\_id + 1
   #return a string version of the ID
   return str(id)

The in-memory database and ID creation functionality are not needed in this implementation.
3. Add code that imports the Firestore client.

4. Create a function that converts a Firestore document to a dictionary.

When you return a book to the caller, you don't want the caller to have to understand Firestore documents. **The interfaces for the books database functions should remain unchanged**, so this implementation continues to return and accept books as Python dictionaries.

The ID for the book must be added to the dictionary before it's returned.

Create a function named `document_to_dict()` which takes a Firestore document as the input parameter and returns a dictionary. The dictionary includes the key-value pairs in the document, and also returns the document ID as the value for the key `id`. If the document does not exist, you should return `None`.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `3c45829aa1cce3d3` | Provenance: `extracted_page`

5. Modify the `read()` function to retrieve a book from the Firestore collection `books`. Your updated function should call the function `document_to_dict()`.

6. Modify the `create()` function to create a book in the Firestore collection `books`.

7. Modify the `update()` function to update a book in the Firestore collection `books`.

8. Modify the `delete()` function to delete a book in the Firestore collection `books`.

9. Modify the `list()` function to return a list of all books from the Firestore collection `books`, *sorted by title*.

That's it! By updating `booksdb.py`, you modify the app to use Firestore as the database without having to change the calling code.

### Test the updated application

1. In Cloud Shell, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully updated the files, the application should now be hosted on port 8080.

**Note:** If you're getting an import error, ensure that you have used pip3 to install the updated requirements that now include the google.cloud.firestore package.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

There are no books in the database because books were being stored into an in-memory dictionary.
3. In the application tab, click **+Add book**.
4. Enter the following information into the form:

| Field | Value |
   | --- | --- |
   | Title | Hamlet |
   | Author | William Shakespeare |
   | Date Published | 1603 |
   | Description | A prince contemplates life, death, and revenge, but mostly just makes puns. |
5. Click **Save**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `daeaf6aa000aa32f` | Provenance: `extracted_page`

You're returned to the view page, and your book details are shown.
6. At the top of the page, click **Books**.

You're returned to the list page, and *Hamlet* is shown in the list.

**Note:** You can add other books if you want, but do not modify Hamlet, which is needed for the next task.
7. In the Google Cloud console, in the **Navigation menu** (), click **Firestore**.

**Note:** Even if you're already on the Firestore console page, you might need to navigate to the page again to see the database.
8. Click **instance-db**.

You should see that a document has been created in the *books* collection for *Hamlet*.
9. In Cloud Shell, to quit the application, enter `CTRL-C`.

### Troubleshooting task 2

Errors that are encountered in your application are currently printed in Cloud Shell. If your application is not working or saving the data to Firestore, use the error information to debug and fix the issue.

If you are having problems getting the books database code to work, the command in the following hint provides a command to replace the entire *booksdb.py* file with working code.

To verify the objective, click **Check my progress**.
Use Firestore for the books database

## Task 3. Use Cloud Storage for book covers

In this task, you use Cloud Storage to store cover images for the books.

A database is typically not the right location to store images. You can't store files in Cloud Shell, because you would want to eventually host the application somewhere else. Cloud Storage is a perfect solution for storing assets that you want to share. Cloud Storage is the primary object store for Google Cloud.

### Create the Cloud Storage bucket

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `fc11873f5ca2eb32` | Provenance: `extracted_page`

To use Cloud Storage, you need to create a [Cloud Storage bucket](https://cloud.google.com/storage/docs/buckets), which is a basic container to hold your data.

1. In the Google Cloud console, in the **Navigation menu** (), click **Cloud Storage > Buckets**.
2. Click **+Create**.
3. For the bucket name, use:

{{{ project\_0.project\_id | project\_id }}}-covers
4. Click **Continue**.
5. Select **Region**.
6. Select .
7. Click **Continue**.
8. Leave the storage class unchanged, and click **Continue**.
9. Clear **Enforce public access prevention on this bucket**.

You're leaving the **Access Control** as **Uniform**, which uses bucket-level permissions for all objects added to the bucket.
10. Click **Create**.

To allow the covers to be visible in the application, you must allow all users to read objects within the bucket.
11. Select the **Permissions** tab and then click **Grant Access**.
12. For **New principals**, enter **allUsers**.
13. For role, select **Cloud Storage Legacy > Storage Legacy Object Reader**.

**Note:** The **Cloud Storage > Storage Object Viewer** role includes permission to list objects in a bucket, which is not needed for this application. The **Cloud Storage Legacy > Storage Legacy Object Reader** role only permits the retrieval of objects, which is more appropriate for this use case.
14. Click **Save**.
15. If you're asked for confirmation, click **Allow Public Access**.

### Update the requirements file

1. In Cloud Shell, in a file editor, open the file `~/bookshelf/requirements.txt`.
2. In the `~/bookshelf/requirements.txt` file, add the following line:

google-cloud-storage==2.17.0

The requirements.txt file should now look like this:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `0466c2f650c32104` | Provenance: `extracted_page`

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
3. Save the file.
4. To install the updated dependency, in Cloud Shell, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Create code that uploads images to Cloud Storage

The `storage.py` file contains code to upload a cover image to Cloud Storage.

1. To create the `storage.py` file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `623d41118e5c8aa8` | Provenance: `extracted_page`

cat > ~/bookshelf/storage.py <<EOF
   from \_\_future\_\_ import absolute\_import
   import datetime
   import os
   from flask import current\_app
   from werkzeug.exceptions import BadRequest
   from werkzeug.utils import secure\_filename
   from google.cloud import storage
   def \_check\_extension(filename, allowed\_extensions):
   """
   Validates that the filename's extension is allowed.
   """
   \_, ext = os.path.splitext(filename)
   if (ext.replace('.', '') not in allowed\_extensions):
   raise BadRequest(
   '{0} has an invalid name or extension'.format(filename))
   def \_safe\_filename(filename):
   """
   Generates a safe filename that is unlikely to collide with existing
   objects in Cloud Storage.
   filename.ext is transformed into filename-YYYY-MM-DD-HHMMSS.ext
   """
   filename = secure\_filename(filename)
   date = datetime.datetime.utcnow().strftime("%Y-%m-%d-%H%M%S")
   basename, extension = filename.rsplit('.', 1)
   return "{0}-{1}.{2}".format(basename, date, extension)
   def upload\_file(file\_stream, filename, content\_type):
   """
   Uploads a file to a given Cloud Storage bucket and returns the public url
   to the new object.
   """
   \_check\_extension(filename, current\_app.config['ALLOWED\_EXTENSIONS'])
   filename = \_safe\_filename(filename)
   #build the name of the bucket
   bucket\_name = os.getenv('GOOGLE\_CLOUD\_PROJECT') + '-covers'
   client = storage.Client()
   #create a bucket object
   bucket = client.bucket(bucket\_name)
   #create an object in the bucket for the specified path
   blob = bucket.blob(filename)
   #upload the contents of the string into the object
   blob.upload\_from\_string(
   file\_stream,
   content\_type=content\_type)
   #get the public URL for the object, which is used for storing a reference

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `0a8b60c1d7fdb670` | Provenance: `extracted_page`

#to the image in the database and displaying the image in the app
   url = blob.public\_url
   return url
   def upload\_image(img):
   """
   Upload the user-uploaded file to Cloud Storage and retrieve its
   publicly accessible URL.
   """
   if not img:
   return None
   public\_url = upload\_file(
   img.read(),
   img.filename,
   img.content\_type
   )
   return public\_url
   EOF

The `upload_file()` function accepts a file stream, a filename, and the content type of the file. The filename's extension is first validated against an approved list of extensions that is created in a future step. The filename is then appended with the current date and time, so that book images that use the same filename when uploading won't conflict. The rest of the function interacts with Cloud Storage.

The bucket name is first built by using the project ID:

bucket\_name = os.getenv('GOOGLE\_CLOUD\_PROJECT') + '-covers'

Next, a reference to an object for the specified bucket and filename is created, and the contents of the image file are uploaded:

client = storage.Client()
   #create a bucket object
   bucket = client.bucket(bucket\_name)
   #create an object in the bucket for the specified path
   blob = bucket.blob(filename)

The file data is then uploaded to Cloud Storage, and the file is made public so that it can be displayed in the web app:

#upload the contents of the string into the object
   blob.upload\_from\_string(
   file\_stream,
   content\_type=content\_type)

The URL is then returned so that it can be stored in the book database and used to display the image.

### Modify templates to display book images

A template is rendered with specific data to produce a web page.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `9e35b4c5cbecbf85` | Provenance: `extracted_page`

The base template doesn't need to be changed, but the content templates (form, list, view) must be changed to display and upload the book covers.

1. In a file editor, open the file `~/bookshelf/templates/form.html`.

The form should be modified to collect the image file.
2. Near the bottom of the form, above the **Save** button control, add the following lines:

<div class="form-group">
   <label for="image">Cover Image</label>
   <input type="file" name="image" id="image" class="form-control"/>
   </div>
   <div class="form-group hidden">
   <label for="imageUrl">Cover Image URL</label>
   <input type="text" name="imageUrl" id="imageUrl" value="{{book.imageUrl}}" class="form-control"/>
   </div>

The *image* input allows the user to upload an image file, and also displays the current image. The *imageUrl* input is hidden, but it stores the public URL of the image, which is added to the database entry for the book.

The form should now look like this:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `d2e7cdb2fe0f3886` | Provenance: `extracted_page`

<form method="POST" enctype="multipart/form-data">
   <div class="form-group">
   <label for="title">Title</label>
   <input type="text" name="title" id="title" value="{{book.title}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="author">Author</label>
   <input type="text" name="author" id="author" value="{{book.author}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="publishedDate">Date Published</label>
   <input type="text" name="publishedDate" id="publishedDate" value="{{book.publishedDate}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="description">Description</label>
   <textarea name="description" id="description" class="form-control">{{book.description}}</textarea>
   </div>
   <div class="form-group">
   <label for="image">Cover Image</label>
   <input type="file" name="image" id="image" class="form-control"/>
   </div>
   <div class="form-group hidden">
   <label for="imageUrl">Cover Image URL</label>
   <input type="text" name="imageUrl" id="imageUrl" value="{{book.imageUrl}}" class="form-control"/>
   </div>
   <button type="submit" class="btn btn-success">Save</button>
   </form>
3. Save the file.
4. In a file editor, open the file `~/bookshelf/templates/view.html`.

The book image should be displayed to the left of the book information.
5. After the line `<div class="media">`, add the following lines:

<div class="media-left">
   {% if book.imageUrl %}
   <img class="book-image" src="{{book.imageUrl}}" width="128" height="192" alt="book cover">
   {% else %}
   <img class="book-image" src="https://storage.googleapis.com/cloud-training/devapps-foundations/no-cover.png" width="128" height="192" alt="no book cover">
   {% endif %}
   </div>

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `12f0401da12120e0` | Provenance: `extracted_page`

This adds a new section to the left of the book details. If the book image exists, it displays that image in this section. Otherwise, it displays a placeholder image.

The `media` div now looks like this:

<div class="media">
   <div class="media-left">
   {% if book.imageUrl %}
   <img class="book-image" src="{{book.imageUrl}}" width="128" height="192" alt="book cover">
   {% else %}
   <img class="book-image" src="https://storage.googleapis.com/cloud-training/devapps-foundations/no-cover.png" width="128" height="192" alt="no book cover">
   {% endif %}
   </div>
   <div class="media-body">
   <h4 class="book-title">
   {{book.title}}
   <small>{{book.publishedDate}}</small>
   </h4>
   <h5 class="book-author">By {{book.author|default('Unknown', True)}}</h5>
   <p class="book-description">{{book.description}}</p>
   </div>
   </div>
6. Save the file.
7. In a file editor, open the file `~/bookshelf/templates/list.html`.

The book image should now be displayed to the left of each book in the list.
8. After the line `<a href="/books/{{book.id}}">`, add the following lines:

<div class="media-left">
   {% if book.imageUrl %}
   <img src="{{book.imageUrl}}" width="128" height="192" alt="book cover">
   {% else %}
   <img src="https://storage.googleapis.com/cloud-training/devapps-foundations/no-cover.png" width="128" height="192" alt="no book cover">
   {% endif %}
   </div>

This contains the same code that you added to the view template.

### Modify main.py

The main code file should upload the image to Cloud Storage when the form is posted, and the image URL should be added to the book data.

1. In a file editor, open the file `~/bookshelf/main.py`.
2. After the import for `booksdb`, add the following line:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `7fd62bdd94089199` | Provenance: `extracted_page`

import storage
3. After the import lines, add the `upload_image_file()` method:

def upload\_image\_file(img):
   """
   Upload the user-uploaded file to Cloud Storage and retrieve its
   publicly accessible URL.
   """
   if not img:
   return None
   public\_url = storage.upload\_file(
   img.read(),
   img.filename,
   img.content\_type
   )
   current\_app.logger.info(
   'Uploaded file %s as %s.', img.filename, public\_url)
   return public\_url

This function calls the library function you created in `storage.py` to upload the cover file to Cloud Storage. It returns the public URL for the uploaded file.
4. Add the following line to the `app.config.update` section:

ALLOWED\_EXTENSIONS=set(['png', 'jpg', 'jpeg', 'gif']),

This limits the extensions that are allowed when uploading a book cover. The configuration should now look like this:

app.config.update(
   SECRET\_KEY='secret',
   MAX\_CONTENT\_LENGTH=8 \* 1024 \* 1024,
   ALLOWED\_EXTENSIONS=set(['png', 'jpg', 'jpeg', 'gif']),
   )
5. In the `add()` function, after the `data = request.form.to_dict(flat=True)` line, add the following code:

image\_url = upload\_image\_file(request.files.get('image'))
   #If an image was uploaded, update the data to point to the image.
   if image\_url:
   data['imageUrl'] = image\_url

This code calls the upload\_image\_file function to upload the image that was added in the form. It also adds the image URL to the book data.
6. In the `edit()` function, after the `data = request.form.to_dict(flat=True)` line, add the following code:

image\_url = upload\_image\_file(request.files.get('image'))
   #If an image was uploaded, update the data to point to the image.
   if image\_url:
   data['imageUrl'] = image\_url

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `f6e6f0d9ff915698` | Provenance: `extracted_page`

This is the same code you added to the `add()` function.
7. Save the file.

### Test the updated application

1. In Cloud Shell, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully updated the files, the application should now be hosted on port 8080.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

The books that were added when the application used Firestore should be displayed. Each book shows the placeholder cover image, because image URLs were not previously added to the database.
3. Click **Hamlet**, and then click **Edit book**.
4. Right-click this *Hamlet* book cover image, and save it to your computer as **hamlet.png**:
5. In the Bookshelf app, for **Cover Image**, click **Choose File**.
6. Select the file that you downloaded (hamlet.png), and click **Open**.
7. Click **Save**.

The book image for *Hamlet* should now be displayed.
8. In the Google Cloud console, in the **Navigation menu** (), click **Cloud Storage > Buckets**.
9. Click the bucket name (-covers).

The cover image is saved to Cloud Storage.

To verify the objective, click **Check my progress**.
Use Cloud Storage for book covers

## Congratulations!

You successfully tested an application in Cloud Shell. You modified the application to use Cloud Client Libraries to store its data in Firestore and to store images in Cloud Storage.

### Next Steps/Learn More

- Learn more about [application development](https://cloud.google.com/learn/training/application-development) on Google Cloud.
- Explore the [Google for Developers YouTube channel](https://www.youtube.com/@GoogleDevelopers).

## End your lab

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685701
ID: `ee8ae460bee20a36` | Provenance: `extracted_page`

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Lab Last Tested November 12, 2026**

Previous

Next

## 17. Quiz: Data storage options (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685702

### [page] Data storage options - Quiz: Data storage options | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685702
ID: `f8a46c0971a04a78` | Provenance: `extracted_page`

# Data storage options - Quiz: Data storage options | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685702

### Quiz: Data storage options

Previous

Next

## 18. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685703, https://www.youtube.com/watch?v=lQzJcydNmsY

### [page] Data storage options - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685703
ID: `c55ccd43132d96f7` | Provenance: `extracted_page`

# Data storage options - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685703

Previous

Mark as completed
Next

### [video_transcript] Video lQzJcydNmsY
Source: https://www.youtube.com/watch?v=lQzJcydNmsY
Time: 0.0-108.86s | https://www.youtube.com/watch?v=lQzJcydNmsY&t=0s
ID: `1407c737e5fe6615` | Provenance: `whisper_hq`

Google Cloud has a rich set of services to enable you to store, query, and manage different types of application data. Cloud Storage is a managed service for storing unstructured data. It's ideal for hosting static websites and storing large objects like videos or photos. Firestore is a fully managed, scalable, and serverless document database that scales to meet any demand. It offers a great developer experience for mobile and web applications, with support for live synchronization, offline support, and transactions. Bigtable is a high-performance NoSQL database service, ideal for fast access to very large amounts of data with high read and write throughput. It's ideal for large analytical and operational workloads. Cloud SQL is a fully managed database service that helps you set up, maintain, manage, and administer your MySQL, PostgreSQL, and SQL Server databases. It's very useful for migrating existing applications to Google Cloud without having to refactor all of your data access. AlloyDB is a fully managed, high-performance PostgreSQL database service that is useful for applications that require a mix of transactional and analytical processing. Spanner is Google Cloud's fully managed relational database service, offering both strong consistency and horizontal scalability. It's ideal for low-latency transactional systems, especially those systems with global scale. BigQuery is Google Cloud's serverless enterprise data warehouse that scales with your data. It's a great solution for OLAP workloads. MemoryStore is a fully managed, scalable, secure, and highly available in-memory service for caching application data. With all of these options, you can find managed services to handle all of your application's data needs.

## 19. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685704, https://www.youtube.com/watch?v=8YKUj_BxliA

### [page] Handling authentication and authorization - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685704
ID: `eec385ca450acdc5` | Provenance: `extracted_page`

# Handling authentication and authorization - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685704

Previous

Mark as completed
Next

### [video_transcript] Video 8YKUj_BxliA
Source: https://www.youtube.com/watch?v=8YKUj_BxliA
Time: 0.08-78.0s | https://www.youtube.com/watch?v=8YKUj_BxliA&t=0s
ID: `ab6d01652dbbcda2` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud Foundations. Module 4 – Handling Authentication and Authorization It can be daunting to implement user authentication and authorization from the beginning in your application. Writing your own code to secure user data leaves you vulnerable to attacks. With Identity and Access Management, or IAM, and Identity Platform Authentication, you have a simple and secure solution for authenticating and authorizing your application users. In this module, you'll learn about IAM principles and how to specify the resources they can access and the operations they can perform on these resources. You'll learn how to use service accounts and other methods to authenticate and authorize applications to invoke Google Cloud APIs, and when to use each method. We discuss how you can use Identity Aware Proxy to control access to your application. The Firebase SDK makes it really easy to implement federated identity management. You learn how to use the Firebase SDK to validate users against credentials stored in an identity platform, Google Cloud's enterprise-grade access management and identity platform. Finally, you learn about Secret Manager and how it can be used to securely store credentials that are required by your application.

## 20. Authorization with IAM (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685705, https://www.youtube.com/watch?v=Hd7jBA4iIFU

### [page] Handling authentication and authorization - Authorization with IAM | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685705
ID: `1a0876d34920a664` | Provenance: `extracted_page`

# Handling authentication and authorization - Authorization with IAM | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685705

Previous

Mark as completed
Next

### [video_transcript] Video Hd7jBA4iIFU
Source: https://www.youtube.com/watch?v=Hd7jBA4iIFU
Time: 0.0-104.6s | https://www.youtube.com/watch?v=Hd7jBA4iIFU&t=0s
ID: `07ecd0c396ac33b5` | Provenance: `whisper_hq`

First, we review IAM authorization. IAM lets you manage access control by defining who, the principal, has what access for which resource. You can grant more granular access to Google Cloud resources by using the security principle of least privilege, which means that you should only grant access to resources that are necessary. You can specify who has access to your resources with IAM principles. A Google account represents a developer, an administrator, or any other person who interacts with Google Cloud. A service account is an account for an application or compute workload, instead of an individual end user. When you run code that's hosted on Google Cloud, the code runs as the account you specify. You can create as many service accounts as needed to represent the different logical components of your application. A Google Group is a named collection of Google accounts and service accounts. Every Google Group has a unique email address that's associated with the group. Google Groups are a convenient way to apply access controls to a collection of users. You can grant and change access controls for a whole group at once instead of one at a time for individual users or service accounts. Google Groups don't have login credentials, and you cannot use Google Groups to establish identity to make a request to access a resource. A Google Workspace account represents a virtual group of all Google accounts that it contains. Google Workspace accounts are associated with your organization's Internet domain name, such as example.com. Like Google Groups, Google Workspace accounts cannot be used to establish identity, but they enable convenient permission management. A Cloud Identity domain is like a Google Workspace account because it represents a virtual group

### [video_transcript] Video Hd7jBA4iIFU
Source: https://www.youtube.com/watch?v=Hd7jBA4iIFU
Time: 104.6-223.71s | https://www.youtube.com/watch?v=Hd7jBA4iIFU&t=104s
ID: `aa77aa4e06e0fde9` | Provenance: `whisper_hq`

of all Google accounts in an organization. however cloud identity domain users don't have access to google workspace applications and features like google workspace accounts a cloud identity domain cannot be used to establish identity google groups google workspace accounts and cloud identity domains are convenient ways to apply access policies to a collection of users you can grant access to principles for a google cloud resource some examples of resources are projects compute engine instances cloud storage buckets, or artifact registry repositories. Permissions determine what operations are allowed on a resource. In the IAM world, permissions are represented in the form of service.resource.verb. For example, pubsub.subscriptions.consume. You cannot assign a permission to a user directly. Instead, you grant the user a role. A role is a collection of permissions. When you grant a role to a user, you grant them all the permissions that the role contains. In this example, all users in the Google group named Staff are granted the Instanced Admin role on Project A. Each user would have all permissions contained in the role. IAM supports three different types of roles. Basic roles are highly permissive roles with broad access. For example, the Viewer role gets read-only access to all resources in a project. Because basic roles are so broad, they are usually not recommended for production environments. Predefined roles provide granular access to specific Google Cloud resources. Predefined roles are created and maintained by Google. An example role is run.invoker, which lets the user invoke Cloud Run services. Custom roles are user-defined and typically maintained for specific needs. You should create and use custom roles when existing predefined roles are too permissive

### [video_transcript] Video Hd7jBA4iIFU
Source: https://www.youtube.com/watch?v=Hd7jBA4iIFU
Time: 223.71-241.73s | https://www.youtube.com/watch?v=Hd7jBA4iIFU&t=223s
ID: `cd1ae622d1ccb9da` | Provenance: `whisper_hq`

for your use case. Because you have full control over the permissions given, custom roles can help enforce the principle of least privilege. The principle of least privilege says that you should provide each principle exactly the permissions necessary for it to do its job. You can grant multiple roles to the same user.

## 21. Authenticating to Google APIs and service accounts (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685706, https://www.youtube.com/watch?v=3N8tjv7Lk18

### [page] Handling authentication and authorization - Authenticating to Google APIs and service accounts | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685706
ID: `d49338df9cb8f876` | Provenance: `extracted_page`

# Handling authentication and authorization - Authenticating to Google APIs and service accounts | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685706

Previous

Mark as completed
Next

### [video_transcript] Video 3N8tjv7Lk18
Source: https://www.youtube.com/watch?v=3N8tjv7Lk18
Time: 0.0-117.0s | https://www.youtube.com/watch?v=3N8tjv7Lk18&t=0s
ID: `242ed2223891f1ce` | Provenance: `whisper_hq`

Next, we discuss authentication in Google Cloud. IAM enables authorization for Google Cloud services, specifying what you're permitted to do. Authentication proves that you are who you say you are. You prove your identity by presenting some kind of credential. If you're an application developer on Google Cloud, you might need to use or create different types of authentication. Your application might need to authenticate to Google and allow access to Google services and resources. You might need to call apps hosted on Google Cloud Services, like Cloud Run. Usually, you want only authenticated callers to access your apps. You might also need to authenticate end users for your application. When you call a Google Cloud service, you're typically making an API call. There are three ways to authorize API calls to Google services. An API key is a string of characters that identifies the application. Using an API key associates a request with a Google Cloud project for billing and quota purposes. A compromised API key will allow full and long-lasting access to the API. So API keys are typically appropriate only for low-security, read-only APIs. Most Google APIs do not accept API keys. A user account represents a person. The account is identified by the email address of the person. The act of logging in uses the email address and a separate credential, usually a password, to create an OAuth token. The token allows limited access to the API based on the user's permissions and expires after a period of time. OAuth tokens are typically more secure than API keys. A service account represents a workload or application and is identified by its unique email address. An OAuth token for a service account provides access to the API based on the roles attached to the service account.

### [video_transcript] Video 3N8tjv7Lk18
Source: https://www.youtube.com/watch?v=3N8tjv7Lk18
Time: 117.0-229.3s | https://www.youtube.com/watch?v=3N8tjv7Lk18&t=117s
ID: `6720942064096a30` | Provenance: `whisper_hq`

We focus first on service account authentication. A service account acts as the identity for an application or a compute workload. The service account is used by your application to call a Google API or service so that users aren't directly involved in the authentication process. Each service account is identified by its unique email address. Service accounts enable authorization because you can assign specific IAM roles to a service account. Service accounts are authenticated by using an RSA private-public key pair. There is no password associated with a service account, so you can't use a service account to log in with the browser. You can assign specific IAM roles to a service account to provide the level of access required by the application. Unlike user accounts, service accounts do not have passwords. Instead, service accounts use RSA key pairs for authentication. The private key for a service account can be downloaded as a service account JSON file. In the early days of service accounts, downloaded service account keys were typically used whenever you needed to authenticate as an application. If you know the private key of a service account's key pair, you can use the private key to request an access token. The resulting access token can be used to interact with Google Cloud APIs on the service account's behalf. For this reason, having access to the private key is similar to knowing a user's password. Service account keys can become a security risk if not managed carefully. There are risks associated with using service account keys. The first risk is credential leakage. Consider what would happen if a developer committed a private key to a public code repository. A bad actor could use this key to gain access to resources in your environment.

### [video_transcript] Video 3N8tjv7Lk18
Source: https://www.youtube.com/watch?v=3N8tjv7Lk18
Time: 229.3-270.3s | https://www.youtube.com/watch?v=3N8tjv7Lk18&t=229s
ID: `03d8b3d3f8c84fde` | Provenance: `whisper_hq`

Another risk is privilege escalation. If a bad actor gets access to a service account key, they could use the key to escalate their own privileges. For example, the bad actor could use a service account with permission on a database to give themselves access to the database. Even after you managed to detect the danger and change the service account key, escalated privileges would remain. A third risk is identity masking. By authenticating as a service account, a bad actor might conceal their identity and actions. The best way to mitigate these risks is to avoid using downloaded service account keys and use other methods to authenticate service accounts whenever possible.

## 22. Choosing an authentication method (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685707, https://www.youtube.com/watch?v=QSWYO-ihZHk

### [page] Handling authentication and authorization - Choosing an authentication method | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685707
ID: `48feb5b10a005dc5` | Provenance: `extracted_page`

# Handling authentication and authorization - Choosing an authentication method | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685707

Previous

Mark as completed
Next

### [video_transcript] Video QSWYO-ihZHk
Source: https://www.youtube.com/watch?v=QSWYO-ihZHk
Time: 0.0-105.4s | https://www.youtube.com/watch?v=QSWYO-ihZHk&t=0s
ID: `399483173a56cebd` | Provenance: `whisper_hq`

There are multiple ways to authenticate to Google Cloud APIs from an application. This diagram will help you choose which method you should use based on your situation. The first question that you need to answer is whether your application is running on Google Cloud. If your app is running on Google Cloud and your app is not running on Google Kubernetes Engine, there are two recommended methods for authentication. For development work in a local environment, you should use the gcloud auth application default login command to let the the application use your user credentials. For applications that are not running in a local development environment, attach a service account directly to the compute or serverless instance on Google Cloud. If your application is running on GKE, workload identity is the best solution. Workload identity allows workloads in your GKE clusters to impersonate IAM service accounts to access Google Cloud APIs. If you're not running your application on Google Cloud, you need to decide whether Federation is possible. You're able to set up Workload Identity Federation for workloads running in other clouds or running on-premises as long as the cloud provider or on-premises deployment can generate an ID token. Workload Identity Federation lets you exchange an external provider token for a Google Cloud access token. With that access token, you can impersonate a regular service account and its permissions without requiring a service account key. If federation is not possible, your last resort is to use service account keys. Take great care to secure any service account keys that are used. Cloud Client Libraries use Application Default Credentials, or ADC, to find your application's credentials and let you access Google Cloud APIs.

### [video_transcript] Video QSWYO-ihZHk
Source: https://www.youtube.com/watch?v=QSWYO-ihZHk
Time: 105.4-223.59s | https://www.youtube.com/watch?v=QSWYO-ihZHk&t=105s
ID: `b844c621d7f1bd69` | Provenance: `whisper_hq`

ADC uses a specific process to search for the application credentials. Your code will not need to change when you move it from your local development environment to a Google Cloud service like Cloud Run or GKE. Apps not running in Google Cloud can also use the same code. ADC checks credential locations in the following order. The existence of a Google application credentials environment variable is checked first. If the environment variable is set, ADC will use the service account file at the path specified by the environment variable. If the environment variable isn't set, ADC next checks a well-known location for user credentials that are set using the G Cloud CLI. Finally, ADC will use an attached service account. Some services let you attach service accounts to a specific resource on the service. For example, Cloud Run allows the attachment of a service account to a specific service or function. ADC will use the service account attached to the service or function. If there is not a service account attached to the specific resource, ADC will use the default service account for the service being used, like Compute Engine, GKE, or Cloud Run. If no credentials are found during all these checks, an error will be raised. The example shows a Python function that automatically finds the credentials. The code makes an authenticated API request without specifying credentials, so ADC will search for the credentials. Returning to our diagram, we explore each of the authentication methods. When you're using a local development environment, you can use the gcloud cli command gcloud auth application default login. This command generates a JSON file containing user access credentials and places it in the well-known location for ADC to find.

### [video_transcript] Video QSWYO-ihZHk
Source: https://www.youtube.com/watch?v=QSWYO-ihZHk
Time: 223.59-341.4s | https://www.youtube.com/watch?v=QSWYO-ihZHk&t=223s
ID: `57ed09da0e59f616` | Provenance: `whisper_hq`

These user access credentials allow the application to make API calls with your user identity. The JSON file is secure, does not include your password, and is time bound. If you have used the G Cloud CLI before, you might be familiar with a similar command, gcloud auth login. G Cloud auth login uses your credentials when you run G Cloud CLI commands, but G Cloud auth application default login uses your credentials when calling from your code. The preferred way to call Google Cloud APIs from applications running on Google Cloud Serverless products or Compute Engine is to use attached service accounts. When you run on a Compute Engine VM, replace the default service account for the VM with the service account created specifically for the application. That service account should be given only the privileges needed by your application. Similarly, when you deploy a service to Cloud Run or create a function on Cloud Run Functions, Attach a service account to the service or function. Attaching a user-managed service account is the preferred way to provide credentials to ADC for production code that runs on Google Cloud. If you're running your application in GKE, workload identity is the recommended way to access Google Cloud APIs in a secure and manageable way. Workload identity allows a Kubernetes service account in your GKE cluster to act as the IAM service account when your application calls Google Cloud APIs. Using Workload Identity lets you assign distinct, fine-grained identities and authorization for each application in your cluster. Workload Identity will automatically exchange Kubernetes service account tokens for IAM tokens when calling Google Cloud APIs. The first step for using Workload Identity is to enable Workload Identity on your cluster.

### [video_transcript] Video QSWYO-ihZHk
Source: https://www.youtube.com/watch?v=QSWYO-ihZHk
Time: 341.4-450.78s | https://www.youtube.com/watch?v=QSWYO-ihZHk&t=341s
ID: `a62d909dd82cc519` | Provenance: `whisper_hq`

You then allow the Kubernetes service account to impersonate the IAM service account you have created. ADC will manage the rest. Sometimes you need to run applications outside of Google Cloud, whether you're running multi-cloud or on-premises. Identity Federation for your workloads lets you grant on-premises or multi-cloud workloads access to Google Cloud APIs without requiring a service account key. Traditionally, applications running outside Google Cloud have used service account keys for access. Service account keys are powerful credentials which can present a security risk when they are not managed correctly. Workload Identity Federation removes the need for service account keys for external applications that use an identity provider that supports OpenID Connect. An OpenID Connect ID token can be exchanged for a short-lived Google Cloud Access token, which allows impersonation of an IAM service account. This process allows the external app to call Google Cloud Services without having to secure or rotate a service account key. When you can't use Federation, you might need to use a service account key to provide external applications with access to Google Cloud APIs. Using service account keys really is a last resort. If you must use service account keys, make sure you're using the best security practices. You should upload a public key for your service account instead of downloading a private key created by Google. You can use your own infrastructure to generate a public and private key pair, and then upload the public key to Google and securely deliver the private key to your runtime environment. This leaves less chance of error when handling your private key. Another best practice for service account keys is to never embed them in program source code or binaries.

### [video_transcript] Video QSWYO-ihZHk
Source: https://www.youtube.com/watch?v=QSWYO-ihZHk
Time: 450.78-474.84s | https://www.youtube.com/watch?v=QSWYO-ihZHk&t=450s
ID: `725bcceb749ee573` | Provenance: `whisper_hq`

Keys can be extracted from binaries, and source code might be hosted in repositories, which makes keys more likely to be compromised. Finally, ensure that your service accounts follow the principle of least privilege. Grant only the minimum set of permissions necessary for the associated application. If the service account key is somehow compromised, you will limit the access for the bad actor.

## 23. Other authentication/authorization methods (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685708, https://www.youtube.com/watch?v=_drPdKykE-c

### [page] Handling authentication and authorization - Other authentication/authorization methods | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685708
ID: `3d3e7599e5379875` | Provenance: `extracted_page`

# Handling authentication and authorization - Other authentication/authorization methods | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685708

Previous

Mark as completed
Next

### [video_transcript] Video _drPdKykE-c
Source: https://www.youtube.com/watch?v=_drPdKykE-c
Time: 0.0-112.26s | https://www.youtube.com/watch?v=_drPdKykE-c&t=0s
ID: `9fb8ccbb11a7e0fb` | Provenance: `whisper_hq`

Now we discuss some other authentication and authorization methods for applications. Your applications might need to access resources on behalf of a user. Examples of use cases where you might want to access resources on behalf of a user include your application needs access to BigQuery datasets that belong to your application users, or your application needs to authenticate as a user to create projects or resources on their behalf. You can use the OAuth 2.0 protocol to access resources on behalf of a user. When your application requests access to the resources, the user is prompted for consent. If consent is provided, the application can then request credentials from an authorization server. The application can use those credentials to access resources on behalf of the user. Another way to provide access to users is to use Identity Aware Proxy, or IAP. IAP controls access to your cloud applications running in your Google Cloud project. IAP verifies a user's identity and determines whether that user should be given access to the application based on configuration. The developer does not need to write code to control access. IAP lets you establish a central authorization layer for applications accessed by HTTPS. IAP helps you adopt an application-level access control model instead of relying on VPNs, network-level firewalls, or complex authorization code in your applications. Firebase is an app development platform that helps you build mobile applications. Firebase Authentication provides features to help you add authentication and identity management to your mobile apps. Firebase Auth supports authentication using passwords, phone numbers, and popular federated identity providers like Google, Apple, and GitHub.

### [video_transcript] Video _drPdKykE-c
Source: https://www.youtube.com/watch?v=_drPdKykE-c
Time: 112.26-167.88s | https://www.youtube.com/watch?v=_drPdKykE-c&t=112s
ID: `37da93c61ed6a789` | Provenance: `whisper_hq`

Firebase Auth provides drop-in auth components that handle UI flows for sign-up and signing-in in edge cases like account recovery. SDKs and ready-made UI libraries make development easy. After a successful login, you can access the user's profile and use the provided token in OAuth 2.0 and OpenID Connect flows for backend services. Identity Platform and Firebase Authentication offer similar functionality. Both let you easily sign in users to your apps by providing back-end services, SDKs, and UI libraries. However, Identity Platform offers additional capabilities designed for enterprise customers. Identity Platform supports signing in with OpenID Connect and SAML authentication. Other enterprise features, such as multi-factor authentication and integration with Identity Proxy are also supported.

## 24. Using Secret Manager (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685709, https://www.youtube.com/watch?v=5mcb-pYLWZc

### [page] Handling authentication and authorization - Using Secret Manager | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685709
ID: `4724967f999908a5` | Provenance: `extracted_page`

# Handling authentication and authorization - Using Secret Manager | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685709

Previous

Mark as completed
Next

### [video_transcript] Video 5mcb-pYLWZc
Source: https://www.youtube.com/watch?v=5mcb-pYLWZc
Time: 0.0-109.3s | https://www.youtube.com/watch?v=5mcb-pYLWZc&t=0s
ID: `b5cbdd807b3eae35` | Provenance: `whisper_hq`

Finally, we discuss Secret Manager. To authenticate with other services and applications, many applications require credentials such as API keys, passwords, or certificates. These credentials must be stored securely. Developers often think about storing the credentials in flat files. Access becomes incredibly easy, but security can be difficult. Not everyone should be able to see this information, so you'd have to use the file operating system to restrict access. However, using flat files can lead to secrets being scattered across your organization's cloud and on-premises infrastructure. Secret Manager provides a secure and convenient way to store sensitive information. You can store, manage, and access secrets as binary blobs or text strings. Only users and applications with the appropriate permissions can access the secret. Keeping all of your secrets in a single place and using IAM to determine who has access Simplify secure management of your secrets. Now we take a quick look at some of the features of Secret Manager. The name of a secret stored in Secret Manager is global, but the secret data can optionally be stored in a specified region. Secrets can be versioned. Each version can have different secret data. There is no limit on the number of versions that can be stored. Versions cannot be modified, but they can be deleted. Service Manager also follows the principle of least privilege. Secrets are created at the project level, and only project owners start with permission to create and access secrets within the project. Other roles must be explicitly granted IAM permissions to access secrets. When cloud audit logs are enabled, every interaction with Secret Manager, including reads and updates, generates an audit entry. This auditing lets you verify

### [video_transcript] Video 5mcb-pYLWZc
Source: https://www.youtube.com/watch?v=5mcb-pYLWZc
Time: 109.3-224.7s | https://www.youtube.com/watch?v=5mcb-pYLWZc&t=109s
ID: `c75c25d284ee9249` | Provenance: `whisper_hq`

that only the appropriate users and apps are accessing your secrets. Secret Manager manages server-side encryption keys on your behalf by using the same hardened key management systems used for Google's own encrypted data. Secret Manager also integrates with Cloud Key Management Service, or Cloud KMS. You can have Cloud KMS encrypt the version for a secret before storing it. After retrieving the version, Cloud KMS will also be needed to decrypt it. Next, we look at how Secret Manager works. First, we create a secret. You can use the Google Cloud Console, the G Cloud CLI, or code to create the secret. In this example, we create the secret by using a gcloud command. The command shown here creates a secret named my secret. The data file parameter takes the secret from standard input, passed in using the piped echo command. The replication policy is set to automatic, which lets the secret payload be stored in any region. A replication policy of user managed lets you specify the regions where the secret might be stored. You can also retrieve secrets using the Google Cloud console, the G Cloud CLI, or code. In this example, we use Python code to retrieve the secret. The secret manager Python SDK can be used to create, update, delete, or access secrets. The first step is to import the secret manager library and create a client. Secrets are accessed by resource name, which includes the project ID, the ID or name of the secret, and the version you want to access. Versions are ordinal numbers, one, two, three, and so on. You can also use the keyword latest to access the latest version for the secret. Retrieving the secret is as easy as passing the name to the library function and decoding the payload. This process provides a secure method

### [video_transcript] Video 5mcb-pYLWZc
Source: https://www.youtube.com/watch?v=5mcb-pYLWZc
Time: 224.7-227.52s | https://www.youtube.com/watch?v=5mcb-pYLWZc&t=224s
ID: `94f86292e2438a85` | Provenance: `whisper_hq`

for using sensitive data within your applications.

## 25. Quiz: Handling authentication and authorization (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685710

### [page] Handling authentication and authorization - Quiz: Handling authentication and authorization | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685710
ID: `c427056b4244bfe5` | Provenance: `extracted_page`

# Handling authentication and authorization - Quiz: Handling authentication and authorization | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685710

### Quiz: Handling authentication and authorization

Previous

Next

## 26. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685711, https://www.youtube.com/watch?v=t6K3dESnkG0

### [page] Handling authentication and authorization - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685711
ID: `899dec9d85107a3c` | Provenance: `extracted_page`

# Handling authentication and authorization - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685711

Previous

Mark as completed
Next

### [video_transcript] Video t6K3dESnkG0
Source: https://www.youtube.com/watch?v=t6K3dESnkG0
Time: 0.08-73.02s | https://www.youtube.com/watch?v=t6K3dESnkG0&t=0s
ID: `cefc2f4fd71485da` | Provenance: `whisper_hq`

We began the discussion by reviewing authorization with Identity and Access Management, or IAM. IAM lets you manage access control by defining who has what access for which resource. Application access to Google Cloud APIs may be controlled using service accounts. Your application assumes the identity of the service account to invoke Google Cloud APIs. You can create one or more service accounts to restrict access to different resources in in your application. You also learned about risks associated with service account keys. A diagram helped explain how to decide which authentication method is best for your application. Identity-Aware Proxy, or IAP for short, lets you control access to your application. It verifies the user's identity and checks whether that user should be allowed to access the application. End users simply use an internet accessible URL to access IAP-secured applications. VPN is required. Firebase authentication and identity platform let you add application users and we discuss the differences between them. Finally, we looked at secret manager which can help you securely store sensitive information for use in your applications.

## 27. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685712, https://www.youtube.com/watch?v=X6LSp3X9CUE

### [page] Adding intelligence to your application - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685712
ID: `d058bee9b35c2917` | Provenance: `extracted_page`

# Adding intelligence to your application - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685712

Previous

Mark as completed
Next

### [video_transcript] Video X6LSp3X9CUE
Source: https://www.youtube.com/watch?v=X6LSp3X9CUE
Time: 0.0-67.24s | https://www.youtube.com/watch?v=X6LSp3X9CUE&t=0s
ID: `250c36921d93f6c6` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud Foundations, Module 5, Adding Intelligence to Your Application. Machine learning is about teaching machines to recognize patterns like humans do. Although even a two-year-old can easily distinguish between an apple and an orange, it's difficult to teach a computer to do the same thing. Google has developed pre-trained machine learning models and made them available to you as easy-to-use Google Cloud APIs. Now, with just a few lines of code, you can add artificial intelligence, or AI, to your own application. In this module, we explore Google's pre-trained machine learning APIs for vision, speech, video intelligence, and natural language processing. Generative AI takes artificial intelligence a step further. Generative AI is a type of artificial intelligence that creates new content based on what it has learned from existing content. Generative AI can make applications more powerful and the development experience more efficient. This module will introduce you to generative AI and explain why developers should care about it.

## 28. Using pre-trained machine learning models (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685713, https://www.youtube.com/watch?v=VlWEBy6Krxs

### [page] Adding intelligence to your application - Using pre-trained machine learning models | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685713
ID: `250157744df74f7d` | Provenance: `extracted_page`

# Adding intelligence to your application - Using pre-trained machine learning models | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685713

Previous

Mark as completed
Next

### [video_transcript] Video VlWEBy6Krxs
Source: https://www.youtube.com/watch?v=VlWEBy6Krxs
Time: 0.0-131.16s | https://www.youtube.com/watch?v=VlWEBy6Krxs&t=0s
ID: `c2fdaaccec9613c8` | Provenance: `whisper_hq`

Pre-trained learning models can help you add powerful features to your applications. Google Cloud offers several pre-trained machine learning models that you can use to add intelligence to your application. Vision AI lets you perform complex image detection. Speech-to-text and text-to-speech enable developers to convert audio to text and text to audio. Translation AI lets you translate an arbitrary string into any supported language. The Cloud Translation API is highly responsive. Websites and applications can use the Cloud Translation API for fast, dynamic translation of text from a source language to a target language. Natural Language AI lets you extract information about entities that are mentioned in text documents, news articles, or blog posts. You can use the Cloud Natural Language API to understand sentiment about your product on social media, or parse intent from customer conversations. Video AI lets you search video files to extract and label entities at the shot, frame, or video level. The Video Intelligence API annotates videos stored in cloud storage and helps you identify key entities in your video and when they occur within the video. Document AI takes unstructured data from documents and transforms it into structured data, making it easier to understand, analyze, and consume. AutoML in Gemini Platform enables users with limited ML expertise to train high-quality models specific to their business needs. AutoML lets you train models on images, tabular data, or videos without writing any code. You can also use your own data to build and train your own custom ML models by using frameworks like TensorFlow and PyTorch. It's really easy to invoke the REST APIs to implement machine learning in your application. No ML knowledge is required.

### [video_transcript] Video VlWEBy6Krxs
Source: https://www.youtube.com/watch?v=VlWEBy6Krxs
Time: 131.16-233.94s | https://www.youtube.com/watch?v=VlWEBy6Krxs&t=131s
ID: `460885fa639e4e9b` | Provenance: `whisper_hq`

In this example, we are using the Vision API to process an image that's stored in cloud storage. We invoke the REST API and send it a JSON request, and we receive a JSON response with the attributes that describe the image. Let's take a look at a few examples now. The Vision API can categorize objects under labels and perform optical character recognition, or OCR. The Vision API can detect landmarks, logos, faces, and explicit content. For example, the Vision API can analyze faces and return information about emotions and headwear. In the wedding picture, the API accurately returns the emotional expressions on the faces in the picture. In the picture of the Sphinx, Vision API correctly detects that the image is from the Sphinx in Las Vegas and not the Sphinx in Egypt. The Speech-to-Text API enables developers to convert audio to text. It handles 110 languages and variants to support your global user base. You can transcribe the text of users dictating to an application's microphone, enable command and control through voice, transcribe audio files, and more. Here's an example of how Google uses machine learning. Google's conference room systems perform occupancy detection by using motion detection with a VC camera. Every 30 seconds, the system sends a PubSub notification indicating whether motion was detected or not. It also sends a PubSub notification when a call starts or ends. If motion is detected between 6 and 8 minutes after the meeting start time, the room counts as occupied. Otherwise, it's empty and is available for someone else to reserve.

## 29. Intro to generative AI (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685714, https://www.youtube.com/watch?v=vzSvs9OZhRc

### [page] Adding intelligence to your application - Intro to generative AI | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685714
ID: `df6123c2b59ebf1e` | Provenance: `extracted_page`

# Adding intelligence to your application - Intro to generative AI | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685714

Previous

Mark as completed
Next

### [video_transcript] Video vzSvs9OZhRc
Source: https://www.youtube.com/watch?v=vzSvs9OZhRc
Time: 0.0-112.92s | https://www.youtube.com/watch?v=vzSvs9OZhRc&t=0s
ID: `4580f2fc39aa7e62` | Provenance: `whisper_hq`

One type of artificial intelligence that you can use for your applications is generative artificial intelligence, or generative AI for short. Generative AI is a type of artificial intelligence that creates new content based on what it has learned from existing content. We call this type of learning training. A statistical model is created by using the existing content. You can provide an input called a prompt to the model, which can predict an expected response new content can be generated based on the expected response how does ai generate new content it learns from a massive amount of existing content such as text images and audio training results in the creation of a foundation model the most popular type of foundation model is a large language model or llm llms are trained on text data only but other types of foundation models might be trained on other types of data like images or programming code the foundation model can then be used directly to generate content and solve general problems such as content extraction or document summarization the model can also be trained further with new data sets in your field to solve specific problems such as financial model generation or healthcare consulting this training results in the creation of a new model that is tailored to your specific needs how is generative ai different from traditional programming and and other types of machine learning? In traditional programming, you have to specify the rules. Then the machine acts on them and returns the answers. For example, using traditional programming, you might specify these attributes of a cat. Type, animal, legs, four, ears, two, fur, yes, likes, yarn, and catnip. However, writing these algorithms is difficult because it's impossible to implement all possible rules.

### [video_transcript] Video vzSvs9OZhRc
Source: https://www.youtube.com/watch?v=vzSvs9OZhRc
Time: 112.92-220.06s | https://www.youtube.com/watch?v=vzSvs9OZhRc&t=112s
ID: `4f0c2a52143a0717` | Provenance: `whisper_hq`

So you need a new method, machine learning with neural networks. With machine learning, you feed the machine data and answers and let it discover the rules itself. For example, you train the machine on many pictures of cats and other animals. The machine learns the pattern and predicts whether a new picture is a cat. However, this type of learning is typically in a narrow field to solve a specific task. What if you want a machine to develop some fundamental intelligence to solve general problems? Generative AI aims to solve this problem. With generative AI, you feed a machine a huge amount of multimodal data. The machine learns a seemingly endless number of concepts and develops foundation models like an LLM. So when you ask the machine, what's a cat? It can give you everything it learned about a cat. So what are large language models? Large language models refer to large, general purpose language models that can be pre-trained and then fine-tuned for specific purposes. What does large mean? Large has two meanings. First is the enormous size of the training dataset, sometimes at the petabyte scale. Second, it refers to the number of parameters, which now reaches billions and even trillions. Parameters are essentially the memories and knowledge that the machine has learned during model training. Parameters determine the ability of a model to solve a problem, such as predicting text. General purpose means that the models are sufficient to solve common problems. The models work due to the commonality found in a human language, regardless of the specific task you are trying to do. This leads to the last point, pre-trained and fine-tuned. A large language model can be pre-trained for general purpose use with a large dataset.

### [video_transcript] Video vzSvs9OZhRc
Source: https://www.youtube.com/watch?v=vzSvs9OZhRc
Time: 220.06-336.06s | https://www.youtube.com/watch?v=vzSvs9OZhRc&t=220s
ID: `e810a294509dd33e` | Provenance: `whisper_hq`

Later, it can be fine-tuned for a specific purpose by using a much smaller dataset. What are the potential use cases of generative AI? Generative AI can create content and bring your thoughts and visions to life. It can generate stories or poems based on prompts that you provide, or improve images based on instructions. Creation of content is an important benefit of generative AI, but it doesn't end there. Generative AI can summarize knowledge, such as automatically summarizing video, audio, and paragraphs, or generating questions and answers based on the content. Generative AI can do search and discover for you. For example, it can search for a document or discover products based on desired features. Generative AI can also automate workflows. For instance, it can extract and label contracts or classify feedback and create support tickets. You can use generative AI to create powerful and compelling applications. Generative AI revolutionizes how applications are developed. You code your apps with help from your own generative AI-powered coding assistant. include code generation you can generate code based on a natural language description of the desired code and automatically generate unit tests for a piece of code or ask your assistant to optimize code documentation the assistant can add comments to your code or generate release notes based on the changes code explanation you ask your assistant to explain what the code does and how it does it fixing code your ai assistant can find bugs in your code and then fix them code completion as you type your code the context of your code is used to finish the line of code you're writing or your code editor might suggest code for the entire function code translation

### [video_transcript] Video vzSvs9OZhRc
Source: https://www.youtube.com/watch?v=vzSvs9OZhRc
Time: 337.02-361.28s | https://www.youtube.com/watch?v=vzSvs9OZhRc&t=337s
ID: `95a2f521ccc4e69c` | Provenance: `whisper_hq`

take code written in one coding language and have your assistant translate it into another while adhering to coding conventions of the new language. Models developed by Google assist with code generation, code chat, and code completion to provide these features. Gemini provides you this assistance to help you write code faster and more efficiently.

## 30. Lab overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685715, https://www.youtube.com/watch?v=Ni-v8XndA_k

### [page] Adding intelligence to your application - Lab overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685715
ID: `c9f72a08f87f4f28` | Provenance: `extracted_page`

# Adding intelligence to your application - Lab overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685715

Previous

Mark as completed
Next

### [video_transcript] Video Ni-v8XndA_k
Source: https://www.youtube.com/watch?v=Ni-v8XndA_k
Time: 0.32-22.04s | https://www.youtube.com/watch?v=Ni-v8XndA_k&t=0s
ID: `3d6f3d76c841792a` | Provenance: `whisper_hq`

In this lab, adding user authentication and intelligence to your application, you enhance the Bookshelf application by using OAuth to authenticate users. You use Secret Manager to store sensitive application data. Finally, you use the Cloud Translation API to translate the description of the book to to the preferred language of the logged in user.

## 31. Developing Applications on Google Cloud: Adding User Authentication and Intelligence to Your Application (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/874/labs/685716

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `b12f525b27baee6d` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/874/labs/685716

#### Checkpoints

Set up the Python application and necessary resources

Check my progress

/ 15

Create a Book

Check my progress

/ 20

Create OAuth authorization credentials for your application

Check my progress

/ 25

Add login, callback, and logout endpoints

Check my progress

/ 20

Test the Application

Check my progress

/ 20

Set up the Python application and necessary resources

Check my progress

/ 15

Create a Book

Check my progress

/ 20

Create OAuth authorization credentials for your application

Check my progress

/ 25

Add login, callback, and logout endpoints

Check my progress

/ 20

Test the Application

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Cloud Client Libraries](https://cloud.google.com/apis/docs/client-libraries-explained) are the recommended method for calling Google Cloud APIs from your applications. Cloud Client Libraries use the natural conventions and style of the programming language that you're using for your application. Cloud Client Libraries handle low-level communication with the server, including authentication and retry logic.

[Firestore](https://cloud.google.com/firestore/docs/) is a fast, fully managed, serverless, NoSQL document database built for automatic scaling, high performance, and ease of application development.

Google APIs use the [OAuth 2.0](https://developers.google.com/identity/protocols/oauth2) protocol for authentication and authorization.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `dbf14358810bba92` | Provenance: `extracted_page`

[Secret Manager](https://cloud.google.com/secret-manager/docs/overview) lets you store API keys, passwords, certificates, and other sensitive data as binary blobs or text strings.

The [Cloud Translation API](https://cloud.google.com/translate/docs/overview) enables your websites and applications to dynamically translate text programmatically. Cloud Translation can translate text for more than 100 languages, and it can detect the language of source text.

In this lab, you update a [Python](https://www.python.org/) application that manages a list of books. You add the ability to log in to the application by using OAuth, and require the user to log in when adding, editing, or deleting books.

You also use the Cloud Translation API to translate the book descriptions into a different language. You add a user profile that stores the preferred language for the user.

### What you will learn

In this lab, you learn to:

- Create a simple Python [Flask](https://flask.palletsprojects.com/) web application.
- Use Secret Manager to store sensitive application data.
- Use OAuth 2.0 to add user login to an application.
- Use the Cloud Translation API to detect the language of text and translate text.

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `dc6d4f471ad99992` | Provenance: `extracted_page`

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `06e92e8c28d26491` | Provenance: `extracted_page`

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Set up the Python application and necessary resources

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `60d48768b435fc6e` | Provenance: `extracted_page`

In this task, you download the Python application and create the resources used by the current version of the app.

**Note:** For most languages, indentation is used to make code more readable. Python uses indentation to indicate a block of code, so indentation must be correct. The number of spaces used for indentation must be consistent. Mixing space and tabs for indentation can also cause issues. **This lab uses four spaces for Python indentation.**

### Create the Firestore database

1. To create the [Firestore](https://cloud.google.com/firestore/docs/) database, in Cloud Shell, run the following command:

gcloud firestore databases create --location={{{ project\_0.default\_region | region }}}

The Firestore database is used to store book and user profile data.
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the Cloud Storage bucket with the correct permissions

1. To create the [Cloud Storage](https://cloud.google.com/storage/docs/) bucket, run the following command:

gcloud storage buckets create gs://{{{ project\_0.project\_id | project\_id}}}-covers --location={{{ project\_0.default\_region | region }}} --no-public-access-prevention --uniform-bucket-level-access

The Cloud Storage bucket is used to store book cover images. The bucket has [uniform bucket level access](https://cloud.google.com/storage/docs/uniform-bucket-level-access) and does not use [public access prevention](https://cloud.google.com/storage/docs/public-access-prevention).

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `56ff89708b96df58` | Provenance: `extracted_page`

**Note:** If the command fails and the error indicates that the account does not have any valid credentials, try the command again. The permissions for the Google Skills student account might not have propagated yet.
2. To make all objects in the bucket publicly readable, run the following command:

gcloud storage buckets add-iam-policy-binding gs://{{{ project\_0.project\_id | project\_id}}}-covers --member=allUsers --role=roles/storage.legacyObjectReader

To verify the objective, click **Check my progress**.
Set up the Python application and necessary resources

### Copy the Python code to Cloud Shell

1. To copy the Python code from a Cloud Storage bucket into the home directory, run the following command:

gcloud storage cp gs://cloud-training/devapps-foundations/code/lab2/bookshelf.zip ~ && unzip ~/bookshelf.zip -d ~ && rm ~/bookshelf.zip
2. To check the contents of the bookshelf directory, run the following command:

cd ~
   ls -R bookshelf

You should see a list that contains three Python files, a requirements file, and four template files:

bookshelf:
   booksdb.py main.py requirements.txt storage.py templates
   bookshelf/templates:
   base.html form.html list.html view.html

### Install the required dependencies

1. To list the dependencies in the requirements file, run the following command:

cat ~/bookshelf/requirements.txt

The requirements file specifies the following dependencies:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `b7dfa6a417111eb7` | Provenance: `extracted_page`

- [Flask](https://pythonbasics.org/what-is-flask-python/): a web framework module used to design Python web applications
   - [Gunicorn](https://gunicorn.org/): a Python HTTP server that runs on Linux
   - [Cloud Logging](https://cloud.google.com/logging): used to log information from the application
   - [Firestore](https://cloud.google.com/firestore/docs/): a fast, fully managed, serverless, NoSQL document database built for ease of application development
   - [Cloud Storage](https://cloud.google.com/storage/docs/): Google Cloud's unified object storage
2. To install the dependencies in the requirements file, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

[pip](https://pypi.org/project/pip/) is the package installer for Python. This `pip3` command installs the packages specified in the *requirements.txt* file for use with Python version 3.

### Test the application

1. To start the application, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully created the files, the application should now be hosted on port 8080.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. This page displays a list of all existing books. There are no books yet.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
3. Right-click this *Wizard of Oz* book cover image, and save it to your computer as `oz.png`:
4. In the application tab, click **+Add book**.
5. Enter the following information into the form:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `bfa63d628e3ff637` | Provenance: `extracted_page`

| Field | Value |
   | --- | --- |
   | Title | Wonderful Wizard of Oz |
   | Author | Frank L. Baum |
   | Date Published | 1900 |
   | Description | A young girl and her dog are carried away to a magical land, where they meet a bunch of unusual people and learn not to stand under houses. |
6. For **Cover Image**, click **Choose File**.
7. Select the file that you downloaded (oz.png), and click **Open**.
8. Click **Save**.

You're returned to the view page, and your book details are shown.
9. At the top of the page, click **Books**.

You're returned to the list page, and *Wonderful Wizard of Oz* is shown in the list, along with its book cover. The book details are stored in the Firestore database, and the cover image is stored in Cloud Storage.

**Note:** You can add other books, but do not modify Oz. It will be used for the rest of this lab.
10. In Cloud Shell, to quit the application, enter `CTRL-C`.

To verify the objective, click **Check my progress**.
Test the application and create a book

## Task 2. Create OAuth authorization credentials for your application

In this task, you create authorization credentials that identify your application to Google's OAuth 2.0 server.

### Create the OAuth consent screen

When you use OAuth 2.0 for authorization, your app requests one or more scopes of access from a Google Account. Google displays a consent screen to the user to capture the user's consent to share data with the application.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **APIs & Services > OAuth consent screen**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5597c1f70c92a565` | Provenance: `extracted_page`

This page lets you select the type of users that will use your application. Internal users are users within your organization. External users are any users with a Google Account.
2. Click **Get Started**.
3. For **App name**, enter `Bookshelf`.
4. For **User support email**, select the student email.
5. Click **Next**.
6. For **Audience**, select **External**, and then click **Next**.

Users with a test account will be able to log in to the app.
7. On the left panel of the lab instructions, copy the *Username*.
8. For **Email addresses**, paste the copied username, and then click **Next**.
9. Enable the checkbox to agree to the user data policy, and then click **Continue**.
10. Click **Create**.
11. In the navigation menu, click **Branding**.
12. Click **+ Add Domain**.
13. In the **Authorized domains** section, for **Authorized domain 1**, enter `cloudshell.dev`.

When the application is running in Cloud Shell, `cloudshell.dev` is the domain name.
14. Click **Save**.
15. In the navigation menu, click **Data Access**.

Next, you need to select scopes that will be requested of users for your application. Scopes express the types of private user data in the user's Google Account that the application would like to access.

There are three types of scopes:

- *Sensitive scopes* require verification by Google before they can be presented to the user in a consent screen.
    - *Restricted scopes* include even more sensitive information, from apps like Gmail and Drive, and can require a more extensive review.
    - *Non-sensitive scopes* are scopes that are less sensitive, and they do not require verification by Google.
16. Click **Add or Remove Scopes**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `af53740d6a7d63c0` | Provenance: `extracted_page`

A list of scopes is presented.
17. At the beginning of the list, select the box next to **openid**.
18. For **Filter**, enter `userinfo.profile`, press Enter, and then select the box next to the `.../auth/userinfo.profile` scope.
19. For **Filter**, clear the userinfo.profile filter, enter `contacts`, press Enter, and then select the box for the `.../auth/contacts` scope.
20. Click **Update**.

You should see two non-sensitive scopes (openid and userinfo.profile), and one sensitive scope (contacts).

**Note:**  This lab will not use the contacts scope, but it's just used as an example. Your applications should use the minimum scopes required for the application.
21. Click **Save**.
22. In the navigation menu, click **Audience**.

Test users are required when users are external and publishing status is set to **Testing**.
23. Click **+ Add Users**.
24. On the left panel of the lab instructions, copy the **Username** again.
25. In the **Add users** pane, paste the copied username into the box, and then click **Save**.

### Create the OAuth 2.0 credentials

1. In the navigation menu, click **Clients**, and then click **+ Create Client**.
2. For **Application type**, select **Web application**.
3. For **Name**, enter `Bookshelf`.
4. For **Authorized redirect URIs**, click **+ Add URI**.

The URI specified here will be used when Google redirects the browser back to the application after capturing user consent.
5. To get the redirect URI, in Cloud Shell, run the following command:

echo "https://8080-${WEB\_HOST}/oauth2callback"
6. Copy the URI that was created by the echo command, and then, for **URIs 1**, paste in the URI.
7. Click **Create**.
8. Click **Download JSON**, and then save the client secret JSON to your local machine.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `d603b7f97fdd030a` | Provenance: `extracted_page`

The client secret file will be used to verify your app with Google.
9. Click **Ok**.
10. In Cloud Shell, click **More** () in the top-right toolbar, and then click **Upload**.
11. Click **Choose Files**, and select the client secret JSON file, and then click **Open**.
12. Click **Upload**.

The client secret JSON file is now available in the home directory. The contents of this file will be used during the OAuth process.
13. In Cloud Shell, run the following command:

cat ~/client\_secret\_\*.json

The JSON contents include the *client\_secret*, which should be treated like a password. For example, you never want to store this JSON file into a code repository.

### Store client secret JSON in Secret Manager

Secret Manager is a secure and recommended place to store the client secret JSON file.

1. To enable the Secret Manager API, run the following command:

gcloud services enable secretmanager.googleapis.com
2. To rename the client secret file, run the following command:

mv ~/client\_secret\*.json ~/client\_secret.json
3. To create the secret, run the following command:

gcloud secrets create bookshelf-client-secrets --data-file=$HOME/client\_secret.json

There is now a secret named `bookshelf-client-secrets` that can be accessed from your application.

Another secret value that is needed for your application is the Flask secret key, which is used to sign information in cookies.
4. To create a secret for the Flask secret key, run the following command:

tr -dc A-Za-z0-9 </dev/urandom | head -c 20 | gcloud secrets create flask-secret-key --data-file=-

This command creates a random 20 character alphanumeric password, and then stores it in a secret named `flask-secret-key`.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `970501d44e3c1da9` | Provenance: `extracted_page`

To verify the objective, click **Check my progress**.
Create OAuth authorization credentials for your application

## Task 3. Use Secret Manager for retrieving secrets in the application

In this task, you modify the application to use Secret Manager.

### Modify the requirements file to add Secret Manager

1. Open the file called `requirements.txt` with **nano** using the following command:

nano ~/bookshelf/requirements.txt
2. In the requirements file, use the down arrow to move to the first empty line, and then add the following line:

google-cloud-secret-manager==2.24.0

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
3. To save the file and exit, click CTRL-X, click `Y`, and then click Enter.
4. To install the updated versions of the dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Create a function to retrieve secrets

The `secrets.py` file contains code to retrieve secrets from Secret Manager.

1. To create the `secrets.py` file, run the following command:

cat > ~/bookshelf/secrets.py <<EOF
   import os
   from google.cloud import secretmanager
   def get\_secret(secret\_id, version\_id='latest'):
   # create the secret manager client
   client = secretmanager.SecretManagerServiceClient()
   # build the resource name of the secret version
   project\_id = os.getenv('GOOGLE\_CLOUD\_PROJECT')
   name = f"projects/{project\_id}/secrets/{secret\_id}/versions/{version\_id}"
   # access the secret version
   response = client.access\_secret\_version(name=name)
   # return the decoded secret
   return response.payload.data.decode('UTF-8')
   EOF

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `922be45c0c613957` | Provenance: `extracted_page`

The `get_secret()` function accepts a secret ID and an optional version ID. The requested secret is returned from the function.

### Modify main.py to use Secret Manager

The main code file should call Secret Manager to retrieve secrets.

1. In a file editor, open the file `~/bookshelf/main.py`.
2. After the import for `storage`, add the following line:

import secrets

This line imports the *secrets.py* file you just created.
3. In the *app.config.update* function call, change the *SECRET\_KEY* from:

SECRET\_KEY='secret', # don't store SECRET\_KEY in code in a production app

to:

SECRET\_KEY=secrets.get\_secret('flask-secret-key'),

The Flask secret key is no longer stored in the application code.
4. Save the file.

## Task 4. Create functions for OAuth flow

In this task, you add functions that manage the OAuth login flow.

When a user logs in to the web application, the app will start the [OAuth authorization sequence](https://developers.google.com/identity/protocols/oauth2#webserver). OAuth allows the user to authenticate and consent to access being requested by the application. The OAuth authorization sequence looks like this:

The authorization sequence begins when the application redirects the browser to a Google URL. Google handles the user authentication, session selection, and user consent. The result is an authorization code, which the application can exchange for an access token and a refresh token.

The application stores the refresh token for future use, and uses the access token to access Google APIs. The Bookshelf application calls a Google API to retrieve information about the user. When the access token expires, the application uses the refresh token to obtain a new access token.

### Add dependencies

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `8f02a46a5175c080` | Provenance: `extracted_page`

The Python OAuth client for Google requires three more Python packages.

1. In the `~/bookshelf/requirements.txt` file, add the following lines:

google-api-python-client==2.178.0
   google-auth==2.47.0
   google-auth-oauthlib==1.2.2

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
   google-api-python-client==2.178.0
   google-auth==2.47.0
   google-auth-oauthlib==1.2.2
2. Save the file.
3. To install the updated versions of the dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Add OAuth functions to manage the authorization flow

The `oauth.py` file contains code to retrieve an OAuth token from Google.

1. To create the `oauth.py` file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `261b030c2c58f408` | Provenance: `extracted_page`

cat > ~/bookshelf/oauth.py <<EOF
   import google.oauth2.credentials
   import google\_auth\_oauthlib.flow
   from uuid import uuid4
   from googleapiclient.discovery import build
   from werkzeug.exceptions import Unauthorized
   def \_credentials\_to\_dict(credentials):
   """
   Convert credentials mapping (object) into a dictionary.
   """
   return {
   'token': credentials.token,
   'refresh\_token': credentials.refresh\_token,
   'token\_uri': credentials.token\_uri,
   'client\_id': credentials.client\_id,
   'client\_secret': credentials.client\_secret,
   'scopes': credentials.scopes,
   'id\_token': credentials.id\_token,
   }
   def authorize(callback\_uri, client\_config, scopes):
   """
   Builds the URL that will be used for redirection to Google
   to start the OAuth flow.
   """
   # specify the flow configuration details
   flow = google\_auth\_oauthlib.flow.Flow.from\_client\_config(
   client\_config=client\_config,
   scopes=scopes,
   )
   flow.redirect\_uri = callback\_uri
   # create a random state
   state = str(uuid4())
   # get the authorization URL
   authorization\_url, state = flow.authorization\_url(
   # offline access allows access token refresh without reprompting the user
   # using online here to force log in
   access\_type='online',
   state=state,
   prompt='consent',
   include\_granted\_scopes='false',
   )
   return authorization\_url, state
   def handle\_callback(callback\_uri, client\_config, scopes, request\_url, stored\_state, received\_state):
   """
   Fetches credentials using the authorization code in the request URL,
   and retrieves user information for the logged-in user.
   """
   # validate received state
   if received\_state != stored\_state:
   raise Unauthorized(f'Invalid state parameter:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `4062bb2d99eb14be` | Provenance: `extracted_page`

received={received\_state} stored={stored\_state}')
   # specify the flow configuration details
   flow = google\_auth\_oauthlib.flow.Flow.from\_client\_config(
   client\_config=client\_config,
   scopes=scopes
   )
   flow.redirect\_uri = callback\_uri
   # get a token using the details in the request
   flow.fetch\_token(authorization\_response=request\_url)
   credentials = flow.credentials
   oauth2\_client = build('oauth2','v2',credentials=credentials, cache\_discovery=False)
   user\_info = oauth2\_client.userinfo().get().execute()
   return \_credentials\_to\_dict(credentials), user\_info
   EOF

The `authorize()` function starts the authorization sequence. It configures the flow by using the passed in *client\_config* parameter, which will be built from the OAuth configuration JSON string stored as a secret. The *callback\_uri* specifies where Google will call with the authorization code. This URI must match a URI configured as an authorized redirect URI for the Bookshelf application. The `flow.authorization_url()` call builds the full URL for the redirection to Google. A state is created and passed in, and it will be stored in the session to match this call with the eventual callback. The authorization URL and state are returned to the caller.

The `handle_callback()` function is used when the callback is received from Google. The state specified in the callback URL must match the stored state that was sent in the authorization URL. The `flow.fetch_token()` call can then be used to fetch the credentials, including the refresh and access tokens. The returned credentials are then used to call Google and receive user info for the logged-in user. The credentials and user info are then returned to the caller.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `a4ffc9baa24c63a8` | Provenance: `extracted_page`

**Note:** The *oauth2\_client.userinfo()* line might show an error message in your IDE indicating that there is no userinfo member. A Resource object is returned by *build()*, and the valid members are not known at compile time. This error can be ignored.

## Task 5. Add login, callback, and logout endpoints

In this task, you use the OAuth functions you just created to implement login, logout, and callback endpoints.

### Modify the HTML templates

1. To create an *error template*, run the following command:

cat > ~/bookshelf/templates/error.html <<EOF
   {% extends "base.html" %}
   {% block content %}
   <h3>Error: {{error\_message}}</h3>
   {% endblock %}
   EOF

When logging in, the user might encounter an error. This page will be used to display the error.
2. In a file editor, open the file `~/bookshelf/templates/base.html`.

Login and logout links will be added to the application.
3. In the *navbar* section, on the line after the *closing tag (/ul)* of the *unordered list (ul)* with `class="nav navbar-nav"`, add the following section:

<ul class="nav navbar-nav navbar-right">
   {% if session['credentials'] %}
   <div class="navbar-brand">{{session['user'].email}}</div>
   <div class="navbar-brand"><a href="/logout">Logout</a></div>
   {% else %}
   <div class="navbar-brand"><a href="/login">Login</a></div>
   {% endif %}
   </ul>

The file will now look like this:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5bdc6a6cb8b660b3` | Provenance: `extracted_page`

<!DOCTYPE html>
   <html lang="en">
   <head>
   <title>Bookshelf</title>
   <meta charset="utf-8">
   <meta name="viewport" content="width=device-width, initial-scale=1">
   <link rel="stylesheet" href="//maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
   </head>
   <body>
   <div class="navbar navbar-default">
   <div class="container">
   <div class="navbar-header">
   <div class="navbar-brand">Bookshelf</div>
   </div>
   <ul class="navbar-nav">
   <li><a href="/">Books</a></li>
   </ul>
   <ul class="nav navbar-nav navbar-right">
   {% if session['credentials'] %}
   <div class="navbar-brand">{{session['user'].email}}</div>
   <div class="navbar-brand"><a href="/logout">Logout</a></div>
   {% else %}
   <div class="navbar-brand"><a href="/login">Login</a></div>
   {% endif %}
   </ul>
   </div>
   </div>
   <div class="container">
   {% block content %}{% endblock %}
   </div>
   </body>
   </html>

The base template now uses the session to check if the user is logged in. If the user is logged in, the user's email address and a logout link are shown. If the user is not logged in, a login link is shown.
4. Save the file.

### Modify imports

1. In a file editor, open the file `~/bookshelf/main.py`.
2. Add `session` to the *flask* imports.

The flask imports should now look like this:

from flask import current\_app, Flask, redirect, render\_template
   from flask import request, url\_for, session

A *session* will provide access to information that is associated with the logged-in user. The session data will be stored in cookies.
3. After the `cloud_logging import` line, add the following lines:

import json
   import os
   from urllib.parse import urlparse

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `d7e62ae17ffa5651` | Provenance: `extracted_page`

In `main.py`, the `json` library is used to convert the client secret string to a mapping (object), and the `os` library is used to use environment variables. The `urlparse()` function will be used to replace the scheme and hostname in a URL.
4. After the import for `secrets`, add the following line:

import oauth

This imports the OAuth functions you created.

### Add configuration items

1. In the `app.config.update()` function call, add the following lines after the `ALLOWED_EXTENSIONS` line:

CLIENT\_SECRETS=json.loads(secrets.get\_secret('bookshelf-client-secrets')),
   SCOPES=[
   'openid',
   'https://www.googleapis.com/auth/contacts.readonly',
   'https://www.googleapis.com/auth/userinfo.email',
   'https://www.googleapis.com/auth/userinfo.profile',
   ],
   EXTERNAL\_HOST\_URL=os.getenv('EXTERNAL\_HOST\_URL'),

The following configuration items are added:

- `CLIENT_SECRETS` contains a mapping (object) for the OAuth configuration that was stored in Secret Manager.
   - `SCOPES` contains a list of scopes to be requested.
   - `EXTERNAL_HOST_URL` is used to determine the callback URL. When you use *Web Preview* with Cloud Shell, the application set to run as localhost (127.0.0.1) port 80 is exposed to the internet on `https://8080-...-cloudshell.dev`. This URL will be used to convert the localhost URL for the callback endpoint to the publicly accessible URL. The value will be passed in as an environment variable.

### Add endpoints and supporting functions

1. After the `log_request()` function (which starts with `def log_request():`), add the following functions:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5e96dc4b0159035d` | Provenance: `extracted_page`

def logout\_session():
   """
   Clears known session items.
   """
   session.pop('credentials', None)
   session.pop('user', None)
   session.pop('state', None)
   session.pop('error\_message', None)
   session.pop('login\_return', None)
   return
   def external\_url(url):
   """
   Cloud Shell routes https://8080-\*\*\*/ to localhost over http
   This function replaces the localhost host with the configured scheme + hostname
   """
   external\_host\_url = current\_app.config['EXTERNAL\_HOST\_URL']
   if external\_host\_url is None:
   # force https
   if url.startswith('http://'):
   url = f"https://{url[7:]}"
   return url
   # replace the scheme and hostname with the external host URL
   parsed\_url = urlparse(url)
   replace\_string = f"{parsed\_url.scheme}://{parsed\_url.netloc}"
   new\_url = f"{external\_host\_url}{url[len(replace\_string):]}"
   return new\_url
   @app.route('/error')
   def error():
   """
   Display an error.
   """
   log\_request(request)
   if "error\_message" not in session:
   return redirect(url\_for('.list'))
   # render error
   return render\_template('error.html', error\_message=session.pop('error\_message', None))
   @app.route("/login")
   def login():
   """
   Login if not already logged in.
   """
   log\_request(request)
   if not "credentials" in session:
   # need to log in
   current\_app.logger.info('logging in')
   # get authorization URL
   authorization\_url, state = oauth.authorize(
   callback\_uri=external\_url(url\_for('oauth2callback', \_external=True)),
   client\_config=current\_app.config['CLIENT\_SECRETS'],
   scopes=current\_app.config['SCOPES'])
   current\_app.logger.info(f"authorization\_url={authorization\_url}")
   # save state for verification on callback
   session['state'] = state
   return

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `aee7a0eea982352c` | Provenance: `extracted_page`

redirect(authorization\_url)
   # already logged in
   return redirect(session.pop('login\_return', url\_for('.list')))
   @app.route("/oauth2callback")
   def oauth2callback():
   """
   Callback destination during OAuth process.
   """
   log\_request(request)
   # check for error, probably access denied by user
   error = request.args.get('error', None)
   if error:
   session['error\_message'] = f"{error}"
   return redirect(url\_for('.error'))
   # handle the OAuth2 callback
   credentials, user\_info = oauth.handle\_callback(
   callback\_uri=external\_url(url\_for('oauth2callback', \_external=True)),
   client\_config=current\_app.config['CLIENT\_SECRETS'],
   scopes=current\_app.config['SCOPES'],
   request\_url=external\_url(request.url),
   stored\_state=session.pop('state', None),
   received\_state=request.args.get('state', ''))
   session['credentials'] = credentials
   session['user'] = user\_info
   current\_app.logger.info(f"user\_info={user\_info}")
   return redirect(session.pop('login\_return', url\_for('.list')))
   @app.route("/logout")
   def logout():
   """
   Log out and return to root page.
   """
   log\_request(request)
   logout\_session()
   return redirect(url\_for('.list'))

The `logout_session()` function clears known session entries.

The `external_url()` function replaces the scheme and hostname of a URL with a different hostname for external access. If the replacement hostname is not specified, the function will ensure that the returned URL is using https.

The `/error` endpoint is used to display an error.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5082c2d5901d7e03` | Provenance: `extracted_page`

The `/login` endpoint checks the session to see if a user is logged in. A user is logged in if credentials are stored in the session. If the user is not logged in, `oauth.authorize()` is called to get the authorization URL and state for the redirection to Google. The state is saved in the session, and then the browser is redirected to the authorization URL.

The `/oauth2callback` endpoint is called by Google during the authorization process. If there was an error, then the process was unsuccessful, and the user is redirected to the error page. If not an error, `handle_callback()` is called to retrieve the token and user information. At the end of the process, the user is redirected to the previous page where the login was automatically started, or to the root page (book list) if there is no return location.

The `/logout` endpoint logs out the user by removing credentials and user data from the session, and returns to the root page.

### Force log in when adding, editing, or deleting books

A user can browse the books on the bookshelf without being logged in. However, it makes sense to force a user to log in before they can modify the books in any way.

When a user tries to add, edit, or delete a book, but they are not logged in, they should be forced to login.

1. In the `add()` function, directly after the call to `log_request()`, add the following lines:

# must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.add')
   return redirect(url\_for('.login'))

In `add()`, if the user is not logged in, they are returned to the add page after login.
2. In the `edit()` function, directly after the call to `log_request()`, add the following lines:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `91448881e87d09a4` | Provenance: `extracted_page`

# must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.edit', book\_id=book\_id)
   return redirect(url\_for('.login'))

In `edit()`, if the user is not logged in, they are returned to the edit page for this book after login.
3. In the `delete()` function, directly after the call to `log_request()`, add the following lines:

# must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.view', book\_id=book\_id)
   return redirect(url\_for('.login'))

In `delete()`, if the user is not logged in, they are returned to the view page for this book after login.
4. Save the file.

### Test the application

1. To start the HTTP server, in Cloud Shell, run the following command:

cd ~/bookshelf; EXTERNAL\_HOST\_URL="https://8080-$WEB\_HOST" ~/.local/bin/gunicorn -b :8080 main:app

There is an environment variable being passed in to the application:

- `EXTERNAL_HOST_URL` specifies the scheme and hostname that should be used in the callback URL. If this environment variable is not specified, the redirect\_uri passed to Google in the authorization URL will use the hostname that the application sees in incoming URLs: `127.0.0.1:8080`, which is localhost. [Web Preview](https://cloud.google.com/shell/docs/using-web-preview) forwards requests from the cloudshell.dev URL to localhost (http://127.0.0.1:8080).
   **Note:** If asked to authorize Cloud Shell, click **Authorize**.
2. To open the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. You should see the *Wizard of Oz* book. The user is not logged in.
3. Click **+ Add book**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `2b725f0c1c35a718` | Provenance: `extracted_page`

You must be logged in to add a book, so you're asked to choose an account for signing in with Google:
4. Click the student email, and then click **Continue**.

Google will now obtain consent for any restricted or non-sensitive scopes that are being requested. In this case, downloading all of your contacts is a sensitive scope.
5. Click **Allow**.

You're returned to the application on the *Add book* page. You're logged in, with your email in the upper right corner. If you look at the logs in Cloud Shell, you should see the callback call from Google:

INFO:main:REQ: GET http://127.0.0.1:8080/oauth2callback?state=88789b07-2474-423f-b572-f5d4a3240ace&code=4g0AfJohXm0vtB2eYHnRaAeM8m-VCmnssg5YgrjoJstTLmHaVq8nlbJo5uzIS67NbWTXTOqDw&scope=email%20profile%20openid%20https://www.googleapis.com/auth/contacts.readonly%20https://www.googleapis.com/auth/userinfo.email%20https://www.googleapis.com/auth/userinfo.profile&authuser=0&hd=qwiklabs.net&prompt=consent

The user consented to access, so the parameter named `code` has the authorization code that was subsequently exchanged for the credentials. The scopes allowed are also returned.
6. Click **Books**, and then click **+ Add Book**.

You're already logged in, so you can go directly to the *Add book* page.
7. Click **Logout**, and then click **Login**.
8. Click the student email, then click **Continue**, and then click **Cancel**.

You're returned to the error page. Look at the logs in Cloud Shell. You should see the callback made by Google, which should look something like this:

INFO:main:REQ: GET http://127.0.0.1:8080/oauth2callback?error=access\_denied&state=72342071-c8dc-43be-8184-9f6bd6069cd5

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `c646e6ef6e1eeab9` | Provenance: `extracted_page`

In this case, the consent was not provided, so the authorization code was not returned and the application cannot get credentials for the user.
9. In Cloud Shell, to quit the application, enter `CTRL-C`.

To verify the objective, click **Check my progress**.
Add login, callback, and logout endpoints

## Task 6. Create functions for translation

In this task, you create functions that use the Cloud Translation API to detect text language and translate text.

Calls to the [Cloud Translation API](https://cloud.google.com/translate/docs/overview) use the credentials of the application.

### Add Cloud Translation dependency

The application requires another Python package.

1. In the `~/bookshelf/requirements.txt` file, add the following line:

google-cloud-translate==3.21.1

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
   google-api-python-client==2.178.0
   google-auth==2.47.0
   google-auth-oauthlib==1.2.2
   google-cloud-translate==3.21.1
2. Save the file.
3. To install the updated dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Add translation functions

The `translate.py` file contains code to perform translation.

1. To create the `translate.py` file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `0d2f12d32b87cd9f` | Provenance: `extracted_page`

cat > ~/bookshelf/translate.py <<EOF
   import os
   from google.cloud import translate
   PROJECT\_ID = os.getenv('GOOGLE\_CLOUD\_PROJECT')
   PARENT = f"projects/{PROJECT\_ID}"
   supported\_languages = None
   def get\_languages():
   """
   Gets the list of supported languages.
   """
   # use the global variable
   global supported\_languages
   # retrieve supported languages if not previously retrieved
   if not supported\_languages:
   client = translate.TranslationServiceClient()
   response = client.get\_supported\_languages(
   parent=PARENT,
   display\_language\_code='en',
   )
   supported\_languages = response.languages
   return supported\_languages
   def detect\_language(text):
   """
   Detect the language of the supplied text.
   Returns the most likely language.
   """
   client = translate.TranslationServiceClient()
   response = client.detect\_language(
   parent=PARENT,
   content=text,
   )
   return response.languages[0]
   def translate\_text(text, target\_language\_code):
   """
   Translate the text to the target language.
   """
   client = translate.TranslationServiceClient()
   response = client.translate\_text(
   parent=PARENT,
   contents=[text],
   target\_language\_code=target\_language\_code,
   )
   return response.translations[0]
   EOF

The `get_languages()` function retrieves the list of languages supported by the Cloud Translation API. Each language in the list contains an ID (language\_code) and the display text (display\_name).

The `detect_language()` function detects the language for a text string.

The `translate_language()` function translates text into a specified language.

## Task 7. Create a user profile for language selection and translate descriptions

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `cb35bee91353a972` | Provenance: `extracted_page`

In this task, you create a user profile for logged-in users. A preferred language can be selected for the user.

The profile will be stored in a [Firestore collection](https://firebase.google.com/docs/firestore/data-model#collections) named `profiles`. A default profile with a preferred language of English will be used until the user updates the profile.

### Add functions to read and update profiles

The `profiledb.py` file contains code to read and update user profiles. The email address of the user will be used as the profile key. In this implementation, the only item in the profile will be the preferred language.

1. To create the `profiledb.py` file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `f9aa667f8e592a16` | Provenance: `extracted_page`

cat > ~/bookshelf/profiledb.py <<EOF
   from google.cloud import firestore
   default\_profile = { "preferredLanguage": "en" }
   def \_\_document\_to\_dict(doc):
   if not doc.exists:
   return None
   doc\_dict = doc.to\_dict()
   doc\_dict['id'] = doc.id
   return doc\_dict
   def read(email):
   """
   Return a profile by email.
   """
   db = firestore.Client()
   # retrieve a profile from the database by ID
   profile\_ref = db.collection("profiles").document(email)
   profile\_dict = \_\_document\_to\_dict(profile\_ref.get())
   # return empty dictionary if no profile
   if profile\_dict is None:
   profile\_dict = default\_profile.copy()
   return profile\_dict
   def read\_entry(email, key, default\_value=''):
   """
   Return a profile entry by email and key.
   """
   profile\_dict = read(email)
   return profile\_dict.get(key, default\_value)
   def update(data, email):
   """
   Update a profile, and return the updated profile's details.
   """
   db = firestore.Client()
   # update profile in database
   profile\_ref = db.collection("profiles").document(email)
   profile\_ref.set(data)
   return \_\_document\_to\_dict(profile\_ref.get())
   EOF

The `read()` function retrieves a profile for a specified user. If a profile is not found, a copy of the default profile is returned.

The `read_entry()` function returns a single value from a user's profile. If the key is not found in the user's profile, the passed in default value is returned instead.

The `update()` function creates or overwrites the user's profile with the specified data.

### Add the profile endpoint to view and edit a user profile

1. To create a new template for the user profile in `profile.html`, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `deffc3b641bb99e5` | Provenance: `extracted_page`

cat > ~/bookshelf/templates/profile.html <<EOF
   {# [START form] #}
   {% extends "base.html" %}
   {% block content %}
   <h3>Profile for {{session['user']['email']}}</h3>
   <form method="POST" enctype="multipart/form-data">
   <div class="form-group">
   <label for="preferredLanguage">Preferred Language</label>
   <select id="preferredLanguage" name="preferredLanguage">
   {% for l in languages %}
   {% if l.language\_code == profile['preferredLanguage'] %}
   <option value="{{l.language\_code}}" selected>{{l.display\_name}}</option>
   {% else %}
   <option value="{{l.language\_code}}">{{l.display\_name}}</option>
   {% endif %}
   {% endfor %}
   </select>
   </div>
   <button type="submit" class="btn btn-success">Save</button>
   </form>
   {% endblock %}
   {# [END form] #}
   EOF

This template creates a single form with a select control and a submit button. The select control is loaded with all of the languages passed in using the `languages` list variable. The value of each entry is the `language_code`, and the `display_name` is shown in the select control. The initially displayed language is the `preferredLanguage` specified in the profile.
2. In a file editor, open the file `~/bookshelf/main.py`.
3. After the import for `oauth`, add the following lines:

import translate
   import profiledb

This imports the *translate.py* and *profiledb.py* files you just created.
4. To add the `/profile` endpoint, add the following function after the `/books/<book_id>/delete` endpoint:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `b3518d3f37869563` | Provenance: `extracted_page`

@app.route('/profile', methods=['GET', 'POST'])
   def profile():
   """
   If GET, show the form to collect updated details for the user profile.
   If POST, update the profile based on the specified form.
   """
   log\_request(request)
   # must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.profile')
   return redirect(url\_for('.login'))
   # read existing profile
   email = session['user']['email']
   profile = profiledb.read(email)
   # Save details if form was posted
   if request.method == 'POST':
   # get book details from form
   data = request.form.to\_dict(flat=True)
   # update profile
   profiledb.update(data, email)
   session['preferred\_language'] = data['preferredLanguage']
   # return to root
   return redirect(url\_for('.list'))
   # render form to update book
   return render\_template('profile.html', action='Edit',
   profile=profile, languages=translate.get\_languages())

The profile can only be accessed for logged-in users, so the user is redirected to login if not already logged in.

The email of the logged-in user is taken from the user information in the session, and then the current profile is read.

The profile is rendered by using the *profile.html* template.

After you click the submit button, the profile is updated in the database, the preferred language for the user is stored in the session, and the browser is redirected to the root page.
5. Save the file.

### Navigate to the profile when clicking on the user's email address

1. In a file editor, open the file `~/bookshelf/templates/base.html`.
2. In this file, change the following line from:

<div class="navbar-brand">{{session['user'].email}}</div>

to:

<div class="navbar-brand"><a href="/profile">{{session['user'].email}}</a></div>

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `df2ed44b83dd52b6` | Provenance: `extracted_page`

This changes the displayed email address to a clickable link that redirects to the `/profile` endpoint.
3. Save the file.

### Translate the description on the view page

1. In a file editor, open the file `~/bookshelf/templates/view.html`.
2. In this file, change the following line from:

<p class="book-description">{{book.description}}</p>

to:

{% if translation\_language is not none %}
   <p class="book-description"><strong>Description ({{description\_language}}): </strong>{{book.description}}</p>
   <p class="book-description"><strong>Translation ({{translation\_language}}): </strong>{{translated\_text}}</p>
   {% else %}
   <p class="book-description"><strong>Description: </strong>{{book.description}}</p>
   {% endif %}

If translation\_language is not specified, the description is unchanged. However, if there is a translation language, then the language of the original description is displayed, and the next line shows the translated version with the text. The view endpoint must pass in this extra information.
3. Save the file.
4. In a file editor, open the file `~/bookshelf/main.py`.
5. After the `log_request()` function (which starts with `def log_request():`), add the following code:

# build a mapping of language codes to display names
   display\_languages = {}
   for l in translate.get\_languages():
   display\_languages[l.language\_code] = l.display\_name

The *detect\_language()* function returns a detected language code, but no display name. This code creates a mapping from language code to display name. This will be used for displaying the detected language on the view template.
6. Replace the *entire view endpoint* code with the following:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `25aa242a7c048c73` | Provenance: `extracted_page`

@app.route('/books/<book\_id>')
   def view(book\_id):
   """
   View the details of a specified book.
   """
   log\_request(request)
   # retrieve a specific book
   book = booksdb.read(book\_id)
   current\_app.logger.info(f"book={book}")
   # defaults if logged out
   description\_language = None
   translation\_language = None
   translated\_text = ''
   if book['description'] and "credentials" in session:
   preferred\_language = session.get('preferred\_language', 'en')
   # translate description
   translation = translate.translate\_text(
   text=book['description'],
   target\_language\_code=preferred\_language,
   )
   description\_language = display\_languages[translation.detected\_language\_code]
   translation\_language = display\_languages[preferred\_language]
   translated\_text = translation.translated\_text
   # render book details
   return render\_template('view.html', book=book,
   translated\_text=translated\_text,
   description\_language=description\_language,
   translation\_language=translation\_language,
   )

The code now translates the book's description into the user's preferred language and passes the translation and languages to the template.
7. Save the file.

## Task 8. Test the application

1. To start the HTTP server, run the following command:

cd ~/bookshelf; EXTERNAL\_HOST\_URL="https://8080-$WEB\_HOST" ~/.local/bin/gunicorn -b :8080 main:app
2. To open the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. You should see the *Wizard of Oz* book.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
3. If the user is not logged in, click **Login**, and then log the user in by providing consent.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `3e80a3d9200874ac` | Provenance: `extracted_page`

The email address should now be a link.
4. Click the email address.

The profile is displayed. The language select control should show `English`.
5. Change the **Preferred Language** to **Swahili**, and then click **Save**.
6. Click the *Wonderful Wizard of Oz* book.

The view page now contains both the original English description and the Swahili translation.

To verify the objective, click **Check my progress**.
Test the application

## Congratulations!

You successfully modified an application to use OAuth to log in users. You then added a user profile with a preferred language, and you used the Cloud Translation API to provide translations for book descriptions.

### Next Steps/Learn More

- Learn more about [application development](https://cloud.google.com/learn/training/application-development) on Google Cloud.
- Explore the [Google for Developers YouTube channel](https://www.youtube.com/@GoogleDevelopers).

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Lab Last Tested November 9, 2026**

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `9266c05ceef37476` | Provenance: `extracted_page`

Previous

Next

## 32. Quiz: Adding intelligence to your application (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685717

### [page] Adding intelligence to your application - Quiz: Adding intelligence to your application | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685717
ID: `6cc6eaa240d5d90e` | Provenance: `extracted_page`

# Adding intelligence to your application - Quiz: Adding intelligence to your application | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685717

### Quiz: Adding intelligence to your application

Previous

Next

## 33. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685718, https://www.youtube.com/watch?v=CCMy8EBlS1Q

### [page] Adding intelligence to your application - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685718
ID: `6fe11b26de8b74d0` | Provenance: `extracted_page`

# Adding intelligence to your application - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685718

Previous

Mark as completed
Next

### [video_transcript] Video CCMy8EBlS1Q
Source: https://www.youtube.com/watch?v=CCMy8EBlS1Q
Time: 0.42-49.6s | https://www.youtube.com/watch?v=CCMy8EBlS1Q&t=0s
ID: `49f179c8cd5e9b96` | Provenance: `whisper_hq`

We began this discussion by looking at the machine learning services, tools, and pre-trained models that help you add intelligence to your applications. Google Cloud provides pre-trained models for vision, speech, video intelligence, and natural language processing. You can use these pre-trained models, or train your own models, without being a machine learning expert. You can then use these models to build exciting features in your applications. Google Cloud also provides tools like Gemini that can help you use your own data to build customized models. Using these models in your apps is as simple as making API calls. We also discussed generative AI and how it differs from traditional programming. You learned about large language models and we discussed generative AI use cases for applications and application development.

## 34. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685719, https://www.youtube.com/watch?v=_W4r4w4PoZ4

### [page] Deploying applications - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685719
ID: `91369dcce65f9e65` | Provenance: `extracted_page`

# Deploying applications - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685719

Previous

Mark as completed
Next

### [video_transcript] Video _W4r4w4PoZ4
Source: https://www.youtube.com/watch?v=_W4r4w4PoZ4
Time: 0.32-53.56s | https://www.youtube.com/watch?v=_W4r4w4PoZ4&t=0s
ID: `17c1abcc4c04f7e1` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud Foundations, Module 6, Deploying Applications. To run reliable services, you must have reliable release processes. When you have many engineers building separate application components, it's crucial that they are able to run unit tests, integration tests, and other tests quickly. With most user-facing software, teams want to release software often with new features and bug fixes. To enable high release velocity, build, test, and release processes must be automated as much as possible. In this module, you learn the components of a continuous integration and delivery pipeline. You also learn how to build container images for your application by using Cloud Build, and how to push your images to Artifact Registry.

## 35. Continuous integration and delivery (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685720, https://www.youtube.com/watch?v=UREnP5aBw7w

### [page] Deploying applications - Continuous integration and delivery | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685720
ID: `4f3c691eee62bda4` | Provenance: `extracted_page`

# Deploying applications - Continuous integration and delivery | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685720

Previous

Mark as completed
Next

### [video_transcript] Video UREnP5aBw7w
Source: https://www.youtube.com/watch?v=UREnP5aBw7w
Time: 0.24-105.48s | https://www.youtube.com/watch?v=UREnP5aBw7w&t=0s
ID: `2d58717d6115beb3` | Provenance: `whisper_hq`

A continuous integration and continuous delivery pipeline provides a stable, repeatable process for building and deploying your applications. Continuous integration occurs when developers commit their changes into a feature branch in a code repository, and a build service like Cloud Build is automatically triggered. Rules that you have established guide the generation of your application containers and executables. The application's artifacts are then stored in a repository, like Artifact Registry. Continuous delivery is triggered when changes are pushed to the main branch in the repository. The build system builds the code and creates application images. The deployment system, like Cloud Deploy, then deploys application images to Cloud Run or GKE in the staging environment to automatically run integration and performance tests. If all tests pass, the build is tagged as a release candidate build. You can manually approve a release candidate build. This approval can trigger deployment to production environments as a canary or blue-green release. You can monitor the performance of your application in the production environment by using cloud monitoring. If the new deployment functions optimally, you can switch over all of your traffic to this new release. But if you discover problems, you can also quickly roll back to the last stable release. The continuous deployment workflow varies slightly in that there is no manual approval process. The deployment system automatically deploys release candidates to the production environment. When you first get started, this diagram shows a simple CI-CD pipeline that you might build. This type of pipeline provides an efficient and consistent build and deploy process.

### [video_transcript] Video UREnP5aBw7w
Source: https://www.youtube.com/watch?v=UREnP5aBw7w
Time: 105.48-215.42s | https://www.youtube.com/watch?v=UREnP5aBw7w&t=105s
ID: `c7cd916f7de6e75b` | Provenance: `whisper_hq`

However, it's very important to consider security throughout the continuous integration and delivery process. Google Cloud provides several services that will help secure your builds and deployments. Google Cloud provides a comprehensive and modular set of capabilities and tools that you can use to improve the security for your software supply chain. The Assured Open Source Software Service lets you incorporate open Java and Python source packages that have been verified and tested by Google. These packages are built using Google's secure pipelines, and the packages are regularly scanned, analyzed, and tested for vulnerabilities. Google actively finds and fixes vulnerabilities in these packages. Cloud Build can import your source code and verified open source packages and execute your build on Google Cloud Infrastructure. Cloud Build maintains verifiable metadata about the build, helping you to verify that a built artifact was created from trusted sources by a trusted build system. Artifact Registry lets you store, secure, and manage your build artifacts. And Artifact Analysis proactively detects vulnerabilities for artifacts in Artifact Registry. Artifact Analysis provides integrated on-demand and automated scanning for base container images and Maven and Go packages and containers. When you push a Java project to Artifact Registry, Artifact Analysis scans for vulnerabilities within the open source dependencies used by your Maven artifacts. After the initial scan, Artifact Analysis continually monitors the metadata for scanned images in Artifact Registry for new vulnerabilities. Cloud Deploy automates delivery of your applications to a series of target environments in a defined sequence.

### [video_transcript] Video UREnP5aBw7w
Source: https://www.youtube.com/watch?v=UREnP5aBw7w
Time: 216.32-291.56s | https://www.youtube.com/watch?v=UREnP5aBw7w&t=216s
ID: `884185f424be52db` | Provenance: `whisper_hq`

It supports continuous delivery directly to Cloud Run and GKE with one-click approvals and rollbacks. It also displays security insights for deployed applications. Binary Authorization helps establish, maintain, and verify a chain of trust along your software supply chain. Binary Authorization collects attestations, which are digital documents that certify that an image was built by successfully executing a specific, required process. Binary Authorization ensures that an image is deployed only when the attestations meet your organization's policy, policy and it alerts you when policy violations are found. GKE and Cloud Run also contribute to your pipeline security. GKE can assess your container security and give active guidance around cluster settings, workload configuration, and vulnerabilities. It can evaluate your GKE clusters and workloads and provide you with actionable recommendations to improve security. Cloud Run also contains security panel that displays security insights about your builds and vulnerabilities in running services. Software supply chain security helps you fully secure your CI CD pipeline.

## 36. Containers and building application images (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685721, https://www.youtube.com/watch?v=d2TiVv2D20Q

### [page] Deploying applications - Containers and building application images | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685721
ID: `a79662ef9a6aa16b` | Provenance: `extracted_page`

# Deploying applications - Containers and building application images | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685721

Previous

Mark as completed
Next

### [video_transcript] Video d2TiVv2D20Q
Source: https://www.youtube.com/watch?v=d2TiVv2D20Q
Time: 0.08-111.64s | https://www.youtube.com/watch?v=d2TiVv2D20Q&t=0s
ID: `b4195a39562bd111` | Provenance: `whisper_hq`

Now we discuss containerized applications and how they can be built on Google Cloud. Containers are a preferred method for packaging and deploying your applications. Here's a quick refresher on containers. Container-based virtualization is an alternative to hardware virtualization as used in traditional virtual machines. Virtual machines are isolated from one another in part by having each virtual machine have its own instance of the operating system. But operating systems can be slow to boot and can be resource heavy. Containers respond to these problems by using built-in capabilities of modern operating systems to isolate container environments from one another. A process is a running program. In Linux and Windows, the memory address spaces of running processes have long been isolated from one another. Popular implementations of software containers build on this isolation. to take advantage of additional operating system features that give processes the capability to have their own namespaces and limit other processes' access to resources. Containers start much faster than virtual machines and use fewer resources, because each container does not have its own instance of the operating system. Instead, developers configure each container with a minimal set of software libraries to do the job. A lightweight container runtime does the plumbing jobs needed to allow that container to launch and run, calling into the kernel as necessary. The container runtime also determines the image format. Containers can be deployed to both Cloud Run and GKE. So what does a container provide that a virtual machine does not? First, containers provide a clear separation of responsibility. Containers can focus on the application logic and any dependencies that are required for

### [video_transcript] Video d2TiVv2D20Q
Source: https://www.youtube.com/watch?v=d2TiVv2D20Q
Time: 111.64-219.87s | https://www.youtube.com/watch?v=d2TiVv2D20Q&t=111s
ID: `68f374608eefdd3a` | Provenance: `whisper_hq`

the application. The IT operations teams that will deploy and manage the application don't need to worry about application details like software versions and configurations. Second, containers provide workload portability. Containers are lightweight and can run virtually anywhere, from a developer's laptop to a VM running on-premises or in any cloud. The same application that is tested by a developer on their laptop and tested in an integration environment can run in the production environment. This workload portability simplifies promotion of the app during the development lifecycle and lets you move workloads between clouds and data centers with minimal effort. Third, containers provide application isolation. Containers virtualize CPU, memory, storage, and network resources at the operating system level. Applications are effectively running in their own environments, which lets containerized applications running on the same hardware use different versions of dependencies without affecting each other. By abstracting just the OS instead of the whole virtual computer, a container can boot in a fraction of a second. A virtual machine typically takes a minute or more to boot. The container image for your application is a complete package that contains the application binary and all the software required for the application to run. When you deploy the same container image in your development, test, and production environments, your application will perform the same way in each environment. Cloud Build is a fully managed service that lets you set up build pipelines to create a Docker container image for your application and push the image to artifact registry. You don't need to download build tools and container

### [video_transcript] Video d2TiVv2D20Q
Source: https://www.youtube.com/watch?v=d2TiVv2D20Q
Time: 219.87-336.08s | https://www.youtube.com/watch?v=d2TiVv2D20Q&t=219s
ID: `5948a4135189ae95` | Provenance: `whisper_hq`

images to a build machine or manage your own build infrastructure. By using Artifact Registry in Cloud Build, you can create build pipelines that are automatically triggered when you commit code to a repository. In Cloud Build, you can create a build trigger that is executed based on a trigger type. A trigger type specifies whether a build should be triggered based on commits to a particular branch in a repository or commits that contain a particular tag. You create a build configuration file that specifies the steps in the build pipeline. Steps are analogous to commands or scripts that you execute to build your application. Each build step is a Docker container that's invoked by Cloud Build when the build is executed. The step name identifies the container to invoke for the build step. The images attribute contains the name of the container image to be created by this build configuration. Cloud Build lets you use different code repositories, tag container images to enable searches, and create build steps that perform operations like downloading and processing data. The build configuration can be specified in a YAML or JSON format. Cloud Build mounts your source code into the slash workspace directory of the Docker container associated with a build step. The artifacts produced by each build step are persisted in the slash workspace folder and can be used by the following build step. Cloud Build automatically pushes the built container image to Artifact Registry. In Artifact Registry, you can view the status and history of builds for a given container. Cloud Build can also publish build status notifications to PubSub. You can subscribe to these notifications to act based on build status or other attributes.

## 37. Quiz: Deploying applications (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685722

### [page] Deploying applications - Quiz: Deploying applications | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685722
ID: `3da579e852fb63b2` | Provenance: `extracted_page`

# Deploying applications - Quiz: Deploying applications | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685722

### Quiz: Deploying applications

Previous

Next

## 38. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685723, https://www.youtube.com/watch?v=Qq_g-M5KGTo

### [page] Deploying applications - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685723
ID: `61385276828efe8a` | Provenance: `extracted_page`

# Deploying applications - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685723

Previous

Mark as completed
Next

### [video_transcript] Video Qq_g-M5KGTo
Source: https://www.youtube.com/watch?v=Qq_g-M5KGTo
Time: 0.32-15.12s | https://www.youtube.com/watch?v=Qq_g-M5KGTo&t=0s
ID: `01b25507271521ad` | Provenance: `whisper_hq`

In this module, you learned how continuous integration and delivery can be used to build a repeatable process for building and deploying your applications. We also discussed how to build and maintain container images by using Cloud Build and Artifact Registry.

## 39. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685724, https://www.youtube.com/watch?v=k4tG4WnGq54

### [page] Compute options for your application - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685724
ID: `370c530482c5f72c` | Provenance: `extracted_page`

# Compute options for your application - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685724

Previous

Mark as completed
Next

### [video_transcript] Video k4tG4WnGq54
Source: https://www.youtube.com/watch?v=k4tG4WnGq54
Time: 0.0-115.1s | https://www.youtube.com/watch?v=k4tG4WnGq54&t=0s
ID: `85c766651396e6d9` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud Foundations, Module 7, Compute Options for Your Application. Google Cloud has a range of compute options that you can use to run your applications. You can choose a platform that matches the needs of your application, including the level of control that you need for the infrastructure. Having more control over the infrastructure usually leads to a greater operational burden. If you use cloud client libraries in your application to work with Google Cloud Services, you can usually move to another platform without reworking your application. In this module, you learn about which use cases are most appropriate for each compute option and how to decide between them. Google Cloud provides a range of platforms to run your applications. Compute Engine lets you create virtual machines, or VMs, that mimic the servers you may have used in a traditional data center. Virtual machines are highly flexible. They let you run the same wide range of applications you can run on physical hardware, but now on Google's infrastructure. Google Kubernetes Engine, or GKE, is Google Cloud's managed service for running containers and managing the virtual machines used to run them. With GKE, a cluster of virtual machines is created for running your containerized applications. When you deploy containerized applications to the cluster, GKE manages the scaling and security for the cluster and applications, reducing the operational costs of running your applications. Cloud Run is a fully managed serverless platform that also runs containerized applications. Unlike with GKE, all infrastructure management for Cloud Cloud Run is abstracted away. Cloud Run automatically scales up and down from zero almost instantaneously, depending on traffic.

### [video_transcript] Video k4tG4WnGq54
Source: https://www.youtube.com/watch?v=k4tG4WnGq54
Time: 115.1-129.74s | https://www.youtube.com/watch?v=k4tG4WnGq54&t=115s
ID: `ee665a0820c078b7` | Provenance: `whisper_hq`

You only pay when your code is running. You can also have Cloud Run create and manage the containers, so you only need to supply the source code. So which Compute Engine should you use to run your applications? Well, it depends.

## 40. Compute Engine (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685725, https://www.youtube.com/watch?v=OMx1PIMEfdg

### [page] Compute options for your application - Compute Engine | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685725
ID: `9eebfd501d1eb281` | Provenance: `extracted_page`

# Compute options for your application - Compute Engine | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685725

Previous

Mark as completed
Next

### [video_transcript] Video OMx1PIMEfdg
Source: https://www.youtube.com/watch?v=OMx1PIMEfdg
Time: 0.14-111.98s | https://www.youtube.com/watch?v=OMx1PIMEfdg&t=0s
ID: `e05dc531e8fbf542` | Provenance: `whisper_hq`

First, we start with Compute Engine. Compute Engine is the most flexible option for running your applications, but it requires the most operational effort to manage. With Compute Engine, you create high-performance virtual machines and then install and run your applications on them. Compute Engine supports predefined machine types for popular configurations, but also lets you create custom machine types to customize CPU and memory for your VMs. Compute Engine lets you create and attach persistent disks and local SSDs. These disks can be accessed like physical disks in a desktop or server. Unlike typical physical disks, Compute Engine disks can be increased in size while they're running. The performance and throughput of persistent disks increase when they increase in size. Compute Engine provides preemptible VMs that are ideal for large compute and batch jobs. If capacity must be reclaimed, Google Cloud can terminate preemptible VMs. For applications that can handle these interruptions, preemptible VMs are available at a discount of at least 60% compared to standard VMs. You can run your choice of operating system on your VMs, including Debian, Ubuntu, Red Hat Enterprise Linux, Rocky Linux, and various other flavors of Linux and Windows. You can also use a shared image from the Google Cloud community or bring your own operating system. Use Compute Engine when you want full control of your infrastructure. Compute Engine enables you to create highly customized VMs for specialized applications that have unique compute or operating system requirements. You can install and patch software that runs on a VM. You can create managed instance groups of VMs based on an instance template and configure global load balancing and auto scaling of the managed instance groups.

### [video_transcript] Video OMx1PIMEfdg
Source: https://www.youtube.com/watch?v=OMx1PIMEfdg
Time: 111.98-170.06s | https://www.youtube.com/watch?v=OMx1PIMEfdg&t=111s
ID: `f6a2dc0b1a6ce43c` | Provenance: `whisper_hq`

Compute Engine can perform health checks and replace unhealthy instances in an instance group. Compute Engine can also auto-scale the number of instances based on the traffic volume in specific regions. Compute Engine offers you the most flexibility to configure your resources for the specific type of application that you need to run. You can install and run any third-party license software on Compute Engine. You can attach Graphics Processing Units and Tensor Processing Units to Compute Engine VMs to accelerate parallel processing and machine learning workloads. You can use Compute Engine for applications that require TCP network protocols other than HTTP or HTTPS. Compute Engine is ideal for lift-and-shift migrations. You can move virtual machines from your on-premises data center or another cloud provider to to Google Cloud without changing your application.

## 41. Google Kubernetes Engine (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685726, https://www.youtube.com/watch?v=6UqHPhiI-wA

### [page] Compute options for your application - Google Kubernetes Engine | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685726
ID: `ce07e0fdca435845` | Provenance: `extracted_page`

# Compute options for your application - Google Kubernetes Engine | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685726

Previous

Mark as completed
Next

### [video_transcript] Video 6UqHPhiI-wA
Source: https://www.youtube.com/watch?v=6UqHPhiI-wA
Time: 0.0-117.62s | https://www.youtube.com/watch?v=6UqHPhiI-wA&t=0s
ID: `ef3b71ddfff6848e` | Provenance: `original_transcript`

Next is Google Kubernetes Engine. Kubernetes is a leading open-source platform for deploying, scaling, and operating containers. Kubernetes, first developed at Google, is now a cloud-native computing foundation project with a large and active community. Kubernetes provides you with a framework to run distributed containerized systems resiliently and at scale. It manages many operational tasks, such as scaling application components, providing network abstractions, orchestrating failovers, rolling out deployments, storage orchestration, and management of secrets and configurations. A Kubernetes cluster contains control plane and worker nodes. The nodes in a cluster are the machines, virtual or physical, that run your applications. The Kubernetes control plane manages the worker nodes and the pods in the cluster. A pod is a group of containers that share networking share networking and storage resources on the node. Google Kubernetes Engine, or GKE, is a managed Kubernetes service on Google infrastructure. GKE helps you deploy, manage, and scale Kubernetes environments for your containerized applications on Google Cloud. More specifically, GKE is a component of the Google Cloud Compute offerings that facilitates bringing your Kubernetes workloads into the cloud. For an unmanaged cluster, you need to manage most of the operational aspects of the cluster yourself. GKE handles much of this operational effort for you automatically by eliminating many of the infrastructure tasks required to create and manage a Kubernetes cluster. With GKE, Google manages most of your cluster tasks. Google manages the control plane, scaling of pods, node patching and upgrades, and the monitoring, availability, and reliability of the cluster. By default, you manage the underlying nodes and node

### [video_transcript] Video 6UqHPhiI-wA
Source: https://www.youtube.com/watch?v=6UqHPhiI-wA
Time: 117.62-226.26s | https://www.youtube.com/watch?v=6UqHPhiI-wA&t=117s
ID: `73e1a3a97152dcc2` | Provenance: `original_transcript`

pools, including provisioning, maintenance, and lifecycle management. You're also responsible for selecting the security and networking configuration for your cluster. This level of management is the standard mode for GKE. GKE Autopilot is a mode of operation in which the entire cluster's infrastructure is managed for you, including control plane, node pools, and nodes. By managing the cluster infrastructure, Autopilot helps reduce operational and maintenance costs while improving resource utilization. Autopilot is a fully managed Kubernetes experience that lets you focus on your workloads instead of the management of the cluster's infrastructure. Autopilot automatically implements GKE hardening guidelines and security and networking best practices, and blocks less safe practices. GKE Standard Mode provides customers with advanced configuration flexibility over the cluster infrastructure. GKE Autopilot mode lets Google provision and manage the entire cluster and underlying infrastructure. You can use different modes for different clusters, depending on how much infrastructure control you need. GKE is fully managed, which means that you don't have to provision the underlying resources. GKE uses a container-optimized operating system to run your workloads. Google maintains this operating system, which is optimized to scale quickly with a minimal resource footprint. When you use GKE, you start by directing the service to instantiate a Kubernetes cluster for you. The GKE auto-upgrade feature, when enabled, ensures that your clusters are always automatically upgraded with the latest stable version of Kubernetes. The virtual machines that host your containers in a GKE cluster are called nodes. Autorepair can automatically repair unhealthy nodes for you.

### [video_transcript] Video 6UqHPhiI-wA
Source: https://www.youtube.com/watch?v=6UqHPhiI-wA
Time: 226.26-337.56s | https://www.youtube.com/watch?v=6UqHPhiI-wA&t=226s
ID: `eff96c6a0d542cf8` | Provenance: `original_transcript`

It performs periodic health checks on each node of the cluster. If a node is determined to be unhealthy and requires repair, GKE will drain the node, thus allowing workloads to gracefully exit. It will then recreate the node. GKE and Kubernetes both support the scaling of workloads within a cluster. GKE also supports scaling of the cluster itself. GKE uses cloud monitoring and cloud logging to help you monitor and understand your application's performance and behavior. GKE seamlessly integrates with many parts of Google Cloud. With Cloud Build, you can use private container images that you've securely stored in Artifact Registry to automate the deployment of your workloads. Identity and Access Management lets you control access by using accounts and role permissions. GKE is integrated with Virtual Private Clouds, or VPCs, which lets you use Google Cloud's networking features. And finally, the Google Cloud Console provides insights into GKE clusters and their resources, thus letting you view, inspect, and delete resources in those clusters. GKE supports any application runtime that you can package as a Docker image. GKE is ideally suited for containerized applications, including third-party containerized software. You can run your container image on Kubernetes in a hybrid or multi-cloud environment. This feature is especially helpful when some parts of your application run on-premises and other parts run in the cloud. You can use GKE to run containerized applications that use network protocols other than HTTP and HTTPS. Managing the infrastructure for Kubernetes environment can be complex. GKE simplifies many of the operational tasks associated with provisioning and managing the infrastructure. With GKE, Google Cloud persistent disks

### [video_transcript] Video 6UqHPhiI-wA
Source: https://www.youtube.com/watch?v=6UqHPhiI-wA
Time: 337.56-457.96s | https://www.youtube.com/watch?v=6UqHPhiI-wA&t=337s
ID: `76d91606c0addc0a` | Provenance: `original_transcript`

are automatically provisioned by default when you create Kubernetes persistent volumes to provide storage for stateful applications. GKE automatically provisions Google Cloud network load balancers when you deploy Kubernetes network load balancer services and provisions Google Cloud HTTP and HTTPS load balancing when you configure Kubernetes ingress resources. This auto-provisioning feature eliminates the need to configure and manage these resources manually. GKE has support for Google Cloud Observability, which provides integration with tools for troubleshooting and application and service monitoring. With GKE, you can implement a robust production-ready AI ML platform with all the benefits of managed Kubernetes. GKE provides infrastructure orchestration that supports GPUs and TPUs for training and service of AI ML workloads at scale. With GKE Standard Mode, you create node pools of VMs with attached GPUs or TPUs, and then allocate GPU or TPU resources to containerized workloads running on those nodes. With GKE Autopilot mode, you specify the GPU or TPU resources you need for your workloads, and GKE can automatically manage nodes that provide those resources. GKE simplifies cluster deployment and scaling. You can describe the compute, memory, network, and storage resources that you want to make available across all the containers required by your applications. GKE will provision and manage the underlying Google Cloud resources automatically. You can either deploy fixed-size clusters or configure clusters to automatically scale. Autoscaling adds or removes compute instances in response to changes in the resource requirements of the containers that run inside the cluster. You deploy and manage your containerized application

### [video_transcript] Video 6UqHPhiI-wA
Source: https://www.youtube.com/watch?v=6UqHPhiI-wA
Time: 457.96-542.84s | https://www.youtube.com/watch?v=6UqHPhiI-wA&t=457s
ID: `923ec8b9ea7b8bc5` | Provenance: `original_transcript`

for GKE the same way you would for any other Kubernetes environment. You can use the kubectl command to perform most operational tasks. Although you can deploy ad hoc resources directly by using kubectl commands, the recommended best practice is to use the YAML manifest files to define configurations. These files define the properties of the containers that are used for the components in your applications. Manifest files can also define the network services, security policies, and other Kubernetes objects that are used to deliver resilient, scalable, containerized applications. Applications can be deployed by using deployments, where Kubernetes continually ensures that a specified number of replicas for a pod or set of pods is running. The deployment shown here is for stateless components. You can also use stateful sets for applications where you need persistent storage. You can also use the YAML manifest to define a range of other resource types. As a part of a continuous integration and delivery CI-CD pipeline, you can generate a new Docker image for each code commit. The CI-CD pipeline can automatically deploy the image to development, test, and production environments. Cloud build, artifact registry, cloud deploy, and GKE can be used to create a strong CI-CD system.

## 42. Cloud Run (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685727, https://www.youtube.com/watch?v=fHH99k-0-Xg

### [page] Compute options for your application - Cloud Run | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685727
ID: `1d9dfc16c4176dbe` | Provenance: `extracted_page`

# Compute options for your application - Cloud Run | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685727

Previous

Mark as completed
Next

### [video_transcript] Video fHH99k-0-Xg
Source: https://www.youtube.com/watch?v=fHH99k-0-Xg
Time: 0.05-122.83s | https://www.youtube.com/watch?v=fHH99k-0-Xg&t=0s
ID: `95b3a0de40bedd29` | Provenance: `whisper_hq`

Next is Cloud Run. Cloud Run is a fully managed compute platform that allows you to run request or event-driven stateless workloads without having to worry about servers. It abstracts away all infrastructure management, such as provisioning, configuring, and managing servers, so you can focus on writing code. It automatically scales up and down from zero, almost instantaneously, depending on traffic, so you never have to worry about scale configuration. Cloud Run also charges you only for the resources you use rounded up to the nearest hundred milliseconds so you never pay for over provision resources. Cloud Run services and functions can also use GPUs. GPU on Cloud Run is fully managed with no extra drivers or libraries needed. The GPU feature offers on-demand availability without requiring reservations. Instances of a Cloud Run service that has been configured to use GPU can scale down to zero for cost savings when not in use. You can configure one GPU per Cloud Run instance. Cloud Run services and functions with configured GPUs are well suited for running AI inference workloads with large language models. They are also appropriate for compute intensive non-AI use cases like video transcoding and 3D rendering. Many serverless platforms add constraints around support for languages and libraries or even restrict the way you code. Cloud Run enables you to write code your way by letting you easily deploy any stateless containers that listen for requests or events delivered over HTTP or gRPC. Containers offer flexibility and portability workloads. With Cloud Run you can build your applications in any language using whatever frameworks and tools you want and deploy them in seconds. You can use a single command to deploy containerized

### [video_transcript] Video fHH99k-0-Xg
Source: https://www.youtube.com/watch?v=fHH99k-0-Xg
Time: 122.83-242.91s | https://www.youtube.com/watch?v=fHH99k-0-Xg&t=122s
ID: `def7bef1d8641f0c` | Provenance: `whisper_hq`

applications. After that, Cloud Run horizontally scales your container image automatically in order to handle receive requests, then scales it down when demand decreases. You only pay for the CPU, memory, and networking that are consumed during request handling. Cloud Run offers several deployment options. All deployment options result in a container image that runs on Google Cloud's fully managed and highly scalable infrastructure. The first deployment type is a container. You can supply any container that uses any base image and runs code written in the programming language of your choice, provided that the container and app it runs follow specific rules. For example, the container and app should listen for requests on a port at 0.0.0.0, and the container should use HTTP without Transport Layer Security, or TLS. TLS is terminated by Cloud Run, and requests are proxied to the container without TLS. You can directly deploy container images stored in Artifact Registry or Docker Hub. The second deployment type is source code. Cloud Run lets you build and deploy source code from a single gcloud run deploy command. When deploying source code, Cloud Build transforms the code into a container image stored in Artifact Registry. You can deploy sources that include a Docker file. If no Docker file is present in the source code directory, source code must be written in one of the languages supported by Google Cloud Buildpacks. The support languages are Python, Node.js, Go, Java, Ruby, PHP, or .NET. The deploy command uses Google Cloud Build Packs and Cloud Build to automatically build container images from your source code. If a Docker file is present in the source code directory, the uploaded source code is built using that Docker file.

### [video_transcript] Video fHH99k-0-Xg
Source: https://www.youtube.com/watch?v=fHH99k-0-Xg
Time: 242.91-358.51s | https://www.youtube.com/watch?v=fHH99k-0-Xg&t=242s
ID: `b1dc7f2e65bff13b` | Provenance: `whisper_hq`

If no Docker file is present, the language you're using is automatically detected, dependencies of the code fetched, and a production-ready container image using a secure base image is built. The built container images are stored in Artifact Registry. Third, you can deploy single-purpose functions that trigger when events are emitted from your cloud infrastructure and services, or from supported third-party providers. For functions, you provide only the function code in one of the supported languages, and a build pack creates the container. Functions are deployed as Cloud Run services. Finally, you can use continuous source deployment from a GitHub repository to deploy a Cloud Run service or function. Cloud Build can automate builds and deployments to Cloud Run when new commits are pushed to a specific branch of a Git repository. You can deploy source code stored in the repository that includes a Dockerfile or is written in one of the programming languages supported by Google Cloud Build Packs. For other repository providers, you can use Cloud Build and Cloud Deploy to set up your own CI-CD continuous deployment to Cloud Run. The Cloud Run developer workflow is a straightforward three-step process. First, use your favorite programming language to write your application. This application should listen for web requests. Second, build and package your application into a container image. Finally, deploy the container image to Cloud Run. When you deploy your container image, you get a unique HTTPS URL. Cloud Run starts your container on demand to handle requests and dynamically adds and removes containers to ensure capacity to handle all incoming requests. When you build a container image, you have full control over how the software is built and how every file is added.

### [video_transcript] Video fHH99k-0-Xg
Source: https://www.youtube.com/watch?v=fHH99k-0-Xg
Time: 358.51-480.16s | https://www.youtube.com/watch?v=fHH99k-0-Xg&t=358s
ID: `94800a4e4e1d0205` | Provenance: `whisper_hq`

Sometimes you need this control. However, building an application is difficult enough already, and sometimes you just want to turn source code into an HTTPS endpoint. You want to ensure that your container image is secure, well-configured, and built in a consistent way. With Cloud Run, you can choose either approach. You can use a container-based workflow or a source-based workflow. When you use the source-based approach, you deploy your source code instead of a container image. Cloud Run then builds your source and packages the application into a secure container image for you automatically. Cloud Run uses build packs to automatically build container images. Build packs transform your application source code into container images that can run on any cloud. Cloud Run can be used for many use cases. Cloud Run is an excellent choice for data processing applications. Because you pay for usage, not provisioned resources, you only pay when data is being processed. Cloud Run can also host small or large web applications and web APIs. Cloud Run scales up when necessary and scales down to zero when it's not in use. Jobs that must be run in response to PubSub or EventArc events are good candidates for Cloud Run. Functions deployed to Cloud Run are single-purpose and are appropriate for many use cases. You can use functions for lightweight extract transform load or ETL operations, or for processing messages that are published to a PubSub topic. Functions can also serve as a target for webhooks, which allow applications or services to make direct HTTP calls to invoke microservices. Functions are ideal for microservices that require a small piece of code to quickly process data in response to an event. Functions let you focus on code. Let's look at Node.js as an example.

### [video_transcript] Video fHH99k-0-Xg
Source: https://www.youtube.com/watch?v=fHH99k-0-Xg
Time: 480.16-580.39s | https://www.youtube.com/watch?v=fHH99k-0-Xg&t=480s
ID: `7f9d2f0756704a0b` | Provenance: `whisper_hq`

When you use the Node.js runtime, your function source code must be exported in a Node.js module. You do not need to upload zip files with package dependencies. You can specify any dependencies for your Node.js function in a package.json file. Cloud Run automatically installs all dependencies before running your code. You can use Cloud Client Libraries to programmatically interact with other Google Cloud services. Cloud Run jobs work differently from HTTP Cloud Run services. A Cloud Run job doesn't listen for and serve HTTP requests. There is no need to listen on a port or start a web server. Instead, the job is executed as a one-off task or as part of a workflow. You can also use Cloud Scheduler to run a job on a regular schedule. When a Cloud Run job finishes, the job exits. Each job can be composed of a single task or multiple independent tasks. Because multiple tasks within a job are independent, the task can be run in parallel. Each task execution is aware of its task index, which is provided to the task in an environment variable. In addition, tasks that fail can be automatically retried. The maximum number of parallel tasks can be specified so that you don't overwhelm backend services with too many concurrent tasks. Each task within a job runs a single container image. This container runs to completion. Like Cloud Run services, Cloud Run jobs run on a fully serverless platform. You don't need to manage any infrastructure to run your jobs.

## 43. Comparisons (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685728, https://www.youtube.com/watch?v=UFun824R7i0

### [page] Compute options for your application - Comparisons | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685728
ID: `4cc0e78dd2e6962b` | Provenance: `extracted_page`

# Compute options for your application - Comparisons | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685728

Previous

Mark as completed
Next

### [video_transcript] Video UFun824R7i0
Source: https://www.youtube.com/watch?v=UFun824R7i0
Time: 0.0-117.65s | https://www.youtube.com/watch?v=UFun824R7i0&t=0s
ID: `e0f38a9564167164` | Provenance: `whisper_hq`

Now we compare the platforms to understand their relative strengths. After we've talked about those platforms, the question remains, where should I run my applications? And the answer is still, it depends. The first question that you might ask is, how much infrastructure control do I need? If you want to lift and shift legacy systems to the cloud, or you have specific licensing requirements that depend on specific hardware, you might need to use Compute Engine. If you can run containers and have hybrid systems on multiple clouds or data centers, or if you have applications that are not HTTP-based, Google Kubernetes Engine might be the right choice. If you want to run stateless containers but not manage the infrastructure at all, or you just need to write event-driven functions to connect cloud services, Cloud Run is probably the best choice. Gaining more control of infrastructure requires more operational effort. When you create a Compute Engine virtual machine, you control the updates for the operating system and software. With GKE, Google manages the virtual machine nodes for your cluster, but you still manage the size of the cluster and decide how to scale each application within the cluster. Cloud Run is serverless. For Cloud Run, you just need to deploy your application, and Google manages the infrastructure and auto-scaling. Another question is, how are my teams structured? If your teams are mostly developer-focused, Cloud Run is probably best for you. If you have both developers and operations teams, you might still use Cloud Run services and functions when appropriate. You might also decide to use Google Kubernetes Engine to integrate with your hybrid systems and have more control over your workloads. Stateful applications and non-HCP network protocols

### [video_transcript] Video UFun824R7i0
Source: https://www.youtube.com/watch?v=UFun824R7i0
Time: 117.65-233.48s | https://www.youtube.com/watch?v=UFun824R7i0&t=117s
ID: `6a0c9ab30ccb0fc4` | Provenance: `whisper_hq`

can also be used with GKE, but not with Cloud Run. If you're modernizing your applications over time, you might need to manage Compute Engine VMs that have been migrated from on-premises data centers. Your operations team must be able to manage the health and security of these virtual machines. Pricing for the platforms is different, which might affect your choice as well. Compute Engine and Google Kubernetes Engine charges are based on the usage of dedicated VMs. Charges are predictable, and these platforms can be ideal when you require consistent capacity for your applications. Cloud Run services and functions are pay-per-use, which can result in significant savings, especially when your traffic patterns are inconsistent. App Engine is a fully managed serverless compute environment. App Engine supports two environments, standard and flexible. Cloud Run is the latest evolution of Google Cloud Serverless, building on the experience of running App Engine for more than a decade. Cloud Run services can handle the same workloads as App Engine services, but Cloud Run offers customers much more flexibility in implementing these services. This flexibility, along with improved integrations with Google Cloud and third-party services, also enables Cloud Run to handle workloads that cannot run on App Engine. Unlike App Engine, Cloud Run can scale up and down almost immediately in response to traffic spikes. And, by default, you pay for Cloud Run services only when requests are being processed. If you are creating a new service, you should use Cloud Run instead of App Engine. Returning to the question, where should I run my applications? The best answer is that you should run each workload on the platform that best fits its requirements.

### [video_transcript] Video UFun824R7i0
Source: https://www.youtube.com/watch?v=UFun824R7i0
Time: 233.48-284.64s | https://www.youtube.com/watch?v=UFun824R7i0&t=233s
ID: `0dfe6999e8bb616d` | Provenance: `whisper_hq`

You don't need to standardize on a single platform, even within a single application. Larger applications might benefit from using multiple platforms that allow them to solve each problem with the correct tool. In general, as you move toward the left, you have more control over your application and infrastructure, but managing that infrastructure requires more operational cost and effort. Most applications written with the cloud client libraries can be easily moved from platform to platform, so you can change your decision later. If you do not have complex infrastructure requirements, start with a serverless platform that lets you focus on the application instead of the infrastructure. If you later want more control over the infrastructure, you can move your application to a platform that requires more operational effort but provides the needed control or flexibility.

## 44. Quiz: Compute options for your application (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685729

### [page] Compute options for your application - Quiz: Compute options for your application | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685729
ID: `d96c68bcffe05610` | Provenance: `extracted_page`

# Compute options for your application - Quiz: Compute options for your application | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685729

### Quiz: Compute options for your application

Previous

Next

## 45. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685730, https://www.youtube.com/watch?v=pExnB1VF3kw

### [page] Compute options for your application - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685730
ID: `08cda50c0a576491` | Provenance: `extracted_page`

# Compute options for your application - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685730

Previous

Mark as completed
Next

### [video_transcript] Video pExnB1VF3kw
Source: https://www.youtube.com/watch?v=pExnB1VF3kw
Time: 0.21-24.27s | https://www.youtube.com/watch?v=pExnB1VF3kw&t=0s
ID: `89cd23de962a38b3` | Provenance: `whisper_hq`

Google Cloud offers a range of compute options depending on your application needs and the level of operational control that you require. We compared the benefits of Compute Engine, GKE, and Cloud Run. Cloud Client Libraries are the recommended way to programmatically interact with Google Cloud Services. With this approach, you can move your application to a different platform when your needs change.

## 46. Overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685731, https://www.youtube.com/watch?v=uDIuztiOJC4

### [page] Monitoring and performance tuning - Overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685731
ID: `b04294fb2133ba90` | Provenance: `extracted_page`

# Monitoring and performance tuning - Overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685731

Previous

Mark as completed
Next

### [video_transcript] Video uDIuztiOJC4
Source: https://www.youtube.com/watch?v=uDIuztiOJC4
Time: 0.43-31.26s | https://www.youtube.com/watch?v=uDIuztiOJC4&t=0s
ID: `10e5415d3a315ba7` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud, Foundations, Module 8, Monitoring and Performance Tuning. Google Cloud Observability combines metrics, logs, and metadata. Whether you're running on Google Cloud, Amazon Web Services, on-premises infrastructure, or a hybrid cloud, you can quickly understand service behaviors and issues from a single, comprehensive view of your environment, and act if needed.

## 47. Google Cloud Observability (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685732, https://www.youtube.com/watch?v=mGEE-TwVE1M

### [page] Monitoring and performance tuning - Google Cloud Observability | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685732
ID: `dd1d69de0afeaab3` | Provenance: `extracted_page`

# Monitoring and performance tuning - Google Cloud Observability | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685732

Previous

Mark as completed
Next

### [video_transcript] Video mGEE-TwVE1M
Source: https://www.youtube.com/watch?v=mGEE-TwVE1M
Time: 0.18-113.34s | https://www.youtube.com/watch?v=mGEE-TwVE1M&t=0s
ID: `a9c66c8af7fda1e1` | Provenance: `whisper_hq`

We start by looking at the components of Google Cloud Observability. The integrated managed services in Google Cloud Observability help you manage your running services and applications. Cloud monitoring provides visibility into the performance, availability, and overall health of cloud applications. You can collect metrics, events, and metadata from Google Cloud services and applications, and create alerting policies to provide timely the awareness of problems in your applications. Cloud Logging is a fully managed service that ingests application and platform log data, as well as custom log data from GKE environments, VMs, and other services inside and outside of Google Cloud. Cloud Logging lets you search and filter your logs and provides you the ability to troubleshoot and analyze log data for your applications. Error reporting counts, analyzes, and aggregates errors produced in your running cloud services. You add the error reporting library to your application and then report an error when it occurs. The error reporting dashboard displays a summary of each error found and the number of occurrences of each error, and notifications can be sent when a new or resolved error occurs. Cloud Trace is a distributed tracing system for Google Cloud that collects latency data from applications and displays it in near real time in the Google Cloud Console. Cloud Trace helps you understand how long it takes your application to handle incoming requests and analyze latency across services in the application. Cloud Profiler uses statistical techniques and low impact instrumentation that runs across all production application instances to provide a complete picture of an application's performance without slowing it down. Cloud Profiler helps you identify and eliminate

### [video_transcript] Video mGEE-TwVE1M
Source: https://www.youtube.com/watch?v=mGEE-TwVE1M
Time: 113.34-224.56s | https://www.youtube.com/watch?v=mGEE-TwVE1M&t=113s
ID: `5a56ffe575862494` | Provenance: `whisper_hq`

potential performance issues. Cloud Monitoring helps increase reliability by giving users the ability to monitor Google Cloud and multi-cloud environments to identify trends and prevent issues. With Cloud Monitoring, you can reduce monitoring overhead and improve your signal-to-noise ratio, letting you detect and fix problems faster. Why should application developers care about monitoring their applications? Monitoring is the foundation of application reliability. With Cloud Monitoring, you can build custom dashboards and use out-of-the-box dashboards to answer basic questions about your application. You can monitor your apps and infrastructure, whether they are running in Google Cloud, on-premises, or in other clouds. These dashboards let you monitor the health of your infrastructure and applications and easily spot anomalies. Monitoring over time also lets you see trends in application usage patterns. How large is my database and how fast is it growing? How quickly is my daily active user count growing? Which features of my application are used the most? Monitoring also can tell you what needs urgent attention. Is the application broken or will it soon break? Alerting on metric trends or limits lets you be notified of issues and fix them before they cause catastrophic failures. Monitoring can also be useful for for conducting retrospective analysis. The latency of our application increased dramatically overnight. What else happened around the same time? Is there a condition that I can alert on to let me fix the issue before it affects users? At a minimum, there are some key metrics that you should capture for your applications. You should create application dashboards that include the four golden signals, latency, traffic, errors, and saturation.

### [video_transcript] Video mGEE-TwVE1M
Source: https://www.youtube.com/watch?v=mGEE-TwVE1M
Time: 224.56-310.94s | https://www.youtube.com/watch?v=mGEE-TwVE1M&t=224s
ID: `319cb7fdef3b47d1` | Provenance: `whisper_hq`

Latency is the amount of time it takes to serve a request. Make sure to distinguish between the latency of successful and unsuccessful requests. For example, an HTTP error that occurs due to a loss of connection to a database or other backend service might be solved really quickly. However, because an HTTP 500 error indicates a failed request, including 500 errors in your overall latency might result in misleading metrics. Traffic is a measure of how much demand is placed on your system. It's measured as a system-specific metric. For example, web server traffic is measured as the number of HTTP or HTTPS requests per second. Traffic to a NoSQL database is measured as the number of read or write operations per second. Errors indicate the number of failed requests. Criteria for failure might be anything, like an explicit error, such as an HTTP 500 error, or a successful HTTP 200 response, but with incorrect content. It might also be a policy error. For example, your application promises a response time of one second, but some requests take over a second. Saturation indicates how full your application is, or what resources are being stretched and reaching target capacity. Systems can degrade in performance before they achieve 100% utilization, so make sure to set utilization targets carefully.

## 48. Logging and metrics (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685733, https://www.youtube.com/watch?v=cIO3p7LD-jA

### [page] Monitoring and performance tuning - Logging and metrics | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685733
ID: `fce6beb225282ea9` | Provenance: `extracted_page`

# Monitoring and performance tuning - Logging and metrics | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685733

Previous

Mark as completed
Next

### [video_transcript] Video cIO3p7LD-jA
Source: https://www.youtube.com/watch?v=cIO3p7LD-jA
Time: 0.0-106.44s | https://www.youtube.com/watch?v=cIO3p7LD-jA&t=0s
ID: `09e7c93e36159e61` | Provenance: `whisper_hq`

Cloud Logging is one of the tools that can be most valuable for app developers. Logs and metrics will help you understand how your application is working. A robust system of logging is crucial for developer productivity and to help you understand the state of your application. Cloud Logging is a real-time log management system with storage, search, analysis, and monitoring support. Cloud Logging automatically collects logs from Google Cloud resources. you can also collect logs from your applications logging is an important tool for developers logs can help you troubleshoot your application using the logs explorer you can view individual log entries and find related log entries logging details about the flow of calls within your application helps you understand how your application is working or why it's not working as intended logs can also be used to analyze application performance for example you can use the log analytics interface to perform aggregate operations on your logs. With this interface you use SQL to query your log data and help you understand performance. You can configure cloud logging to notify you when certain kinds of events occur in your logs. You can create a log based alert to send a notification when a particular pattern appears in a log entry. Alternatively you might want to monitor trends or the occurrence of events over time. time. For these situations, you can create a log-based metric. Log-based metrics are suitable whenever you want to count the occurrences of a message and be notified when the number of occurrences crosses a threshold. Metrics can also be used to observe trends in your data and receive a notification if the values change in an unacceptable way.

### [video_transcript] Video cIO3p7LD-jA
Source: https://www.youtube.com/watch?v=cIO3p7LD-jA
Time: 106.44-223.14s | https://www.youtube.com/watch?v=cIO3p7LD-jA&t=106s
ID: `06f5f7baf2881407` | Provenance: `whisper_hq`

You can install the Ops Agent on Compute Engine instances to stream logs and metrics from third-party applications into cloud logging. The OpsAgent uses FluentBit for high-throughput logging and the OpenTelemetry Collector for metrics. OpsAgent automatically collects logs from standard system log locations, like //var, //log, //syslog. File-based logs can also be configured with customizable paths and refresh interval. OpsAgent also supports flexible processing of log data. You can configure OpsAgent to parse text logs into structured logs, modify log entries by removing, renaming, or setting fields, or exclude logs based on labels and regular expressions. OpsAgent also supports collection of standard system metrics without any configuration. Collected system metrics include CPU, disk, memory, network, and processes. Curated third-party application metrics can also be collected. Apache Tomcat, Apache Web Server, and Nginx are examples of third-party applications that are supported by OpsAgent. Cloud logging is pre-configured in other compute environments. Cloud Run services and functions have built-in support for logging. Logs written by applications are automatically sent to cloud logging. You can also enable logging on Google Kubernetes Engine by enabling the observability for GKE integration for your cluster. Kubernetes logs are not stored permanently within GKE. For example, GKE container logs are removed when their host pod is removed. System logs are periodically removed to free up space for new logs, and cluster events are removed after one hour. Sending logs to cloud logging ensures that log entries are kept as long as you deem necessary. For Cloud Run services and functions, you can simply write to standard

### [video_transcript] Video cIO3p7LD-jA
Source: https://www.youtube.com/watch?v=cIO3p7LD-jA
Time: 223.14-337.52s | https://www.youtube.com/watch?v=cIO3p7LD-jA&t=223s
ID: `5699e83b65b69b7e` | Provenance: `whisper_hq`

out in standard error, and the logs will be automatically delivered to cloud logging. Text strings are put into the text payload field of the log entry. Other fields like the time the log was received, the resource that produced the log entry, and the log name will also be logged with the text message. It's recommended to use structured logs instead of text logs. Text logs do not have a log level, so it can be hard to find the really important content inside the text logs. Fields within a structured log data can be searched using queries, which makes log analysis much easier. For a structured log entry, you log a single line of serialized JSON, which is placed in the JSON payload field of the log entry. When you use structured JSON data, some special fields are stripped from the JSON payload and written to the corresponding field in the generator log entry. For example, you can set the log level by specifying a severity field. The message property will be used as the main display text of the log when it's provided. In this example, the first line would create a text log entry. The rest of the code shows an example of how to create a structured log entry. The structured entry uses special fields to create labels, the log severity, and a component field within the log entry. Another tool you might want to consider for logging and alerting is Prometheus. Prometheus is an open-source systems monitoring and alerting toolkit. It can monitor services running on VMs and Kubernetes. It's a very popular solution for monitoring Kubernetes workloads and clusters, and alerting when the workloads and clusters are not healthy. Prometheus collects and stores metrics as time series data. This time series data can help you see trends in your application metrics.

### [video_transcript] Video cIO3p7LD-jA
Source: https://www.youtube.com/watch?v=cIO3p7LD-jA
Time: 337.52-430.6s | https://www.youtube.com/watch?v=cIO3p7LD-jA&t=337s
ID: `7fcfed075485f7dd` | Provenance: `whisper_hq`

Prometheus also provides a powerful query language, PromQL, which can be used to create dashboards and alerts from your metrics. Prometheus provides many benefits, but it can be difficult to manage and scale Prometheus infrastructure. One solution to this problem is to use Google Cloud Managed Service for Prometheus. Google Cloud Managed Service for Prometheus is a fully managed Prometheus solution that removes the burden of manually managing and operating Prometheus at scale. The solution is also multi-cloud and cross-project. All of your applications, whether running in Google Cloud, other clouds, or on-premises, can be managed in a single pane of glass using cloud monitoring. There are many data collectors available. Managed collectors are recommended for all Kubernetes environments, including GKE. For managed collectors, operation of Prometheus is fully handled by the Kubernetes operator. Self-deployed collectors are drop-in replacements for the normal Prometheus binary. OpenTelemetry collectors and OpsAgent can also both collect metrics that can be used with Prometheus. Managed Service for Prometheus supports any query UI that can call the PromQL query API, including Cloud Monitoring and Grafana. Over 1500 free metrics available in Cloud Monitoring can also be queried, even without sending data to Managed Service for Prometheus. Managed Service for Prometheus also provides a fully cloud-based alerting pipeline for your cloud monitoring and Prometheus metrics.

## 49. Error Reporting (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685734, https://www.youtube.com/watch?v=SBwL8pCgDHM

### [page] Monitoring and performance tuning - Error Reporting | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685734
ID: `58895ae02bf40919` | Provenance: `extracted_page`

# Monitoring and performance tuning - Error Reporting | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685734

Previous

Mark as completed
Next

### [video_transcript] Video SBwL8pCgDHM
Source: https://www.youtube.com/watch?v=SBwL8pCgDHM
Time: 0.32-115.0s | https://www.youtube.com/watch?v=SBwL8pCgDHM&t=0s
ID: `2a3f8ba04f822c8a` | Provenance: `whisper_hq`

Error reporting notifies you of errors in your application and helps you investigate the cause. Error reporting counts, analyzes, and aggregates the crashes in your running cloud services. A centralized error management interface provides sorting and filtering capabilities and shows error details such as timing, occurrences, first and last seen dates, and number of affected users. You can opt-in to receive email and mobile alerts when new errors are found. Application error events are processed and displayed in the interface within seconds. Errors are either reported by the Error Reporting API, or inferred to be errors when Error Reporting inspects log entries for common text patterns such as stack traces. Error events are intelligently grouped into error groups and deduplicated by analyzing stack traces, helping you understand the different errors you're encountering, regardless of the number of occurrences. You can see your application's top or new errors in a clear dashboard. Stack traces are parsed and displayed in a way that helps you focus on what matters. The stack trace for an error event is displayed along with a list of occurrences within the error group, so it's easy to investigate similar error events at the same time. Gemini Cloud Assist can help you debug and resolve Google Cloud errors through in-console explanations, conversational debugging, and deployment and infrastructure diagnostics. You might need to enable error reporting, depending on where your service is running. Error reporting is automatically enabled for Cloud Run services and functions. You can enable error reporting on Google Kubernetes Engine by adding the Cloud Platform Access Scope when you create the cluster. Apps running on Compute Engine will report error events

### [video_transcript] Video SBwL8pCgDHM
Source: https://www.youtube.com/watch?v=SBwL8pCgDHM
Time: 115.0-215.75s | https://www.youtube.com/watch?v=SBwL8pCgDHM&t=115s
ID: `830887ef09f29514` | Provenance: `whisper_hq`

by granting the VM service account the error reporting writer role. Error reporting can be used in many popular languages, including Go, Java, Node.js, PHP, Python, Ruby, or .NET. You can use client libraries, the REST API, or send errors with cloud logging. Here's an example of using the client library to report errors in a node.js app. After including the error reporting library, you just need to create a client and a new error event, add the details to the error event, and then report the error. The error event is reported asynchronously so that your code can continue processing without waiting for delivery of the error event. To see your errors, open the error reporting page in the Google Cloud Console. By default, error reporting shows you a list recently occurring open and acknowledged errors in order of frequency. Errors are grouped and deduplicated by analyzing their stack traces. Error reporting recognizes the common frameworks used for your language and groups errors accordingly. You can sort errors based on number of occurrences or by first and last seen. You can also link an issue tracker link to an an error group. Selecting an error entry opens an error details page. On this page, you can examine information about the error group, including the number of occurrences over time, specific error events, and stack traces. To view the log entry associated with a sample error, click View Logs from any entry in the Recent Samples panel and you will be taken to Logs Explorer.

## 50. Managing performance (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685735, https://www.youtube.com/watch?v=8RLZ9BzashQ

### [page] Monitoring and performance tuning - Managing performance | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685735
ID: `addd872f05201e7d` | Provenance: `extracted_page`

# Monitoring and performance tuning - Managing performance | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685735

Previous

Mark as completed
Next

### [video_transcript] Video 8RLZ9BzashQ
Source: https://www.youtube.com/watch?v=8RLZ9BzashQ
Time: 0.0-111.46s | https://www.youtube.com/watch?v=8RLZ9BzashQ&t=0s
ID: `d03a1f40e722584a` | Provenance: `whisper_hq`

Google Cloud provides other tools that can help you manage the performance and stability of your application. Cloud Trace is a distributed tracing system that collects latency data from your applications and displays it in the Google Cloud console. You can track how requests propagate through your application and receive detailed near real-time performance insights. Cloud Profiler is a statistical low overhead profiler that continuously gathers CPU usage and memory allocation information from your applications. It attributes that information to the source code that generated it, which helps you identify the parts of your application that are consuming the most resources. First, we look at Cloud Trace. Cloud Trace is a distributed tracing system that collects and analyzes latency in your applications. It helps you understand how long it takes your application to handle incoming requests and how long it takes to complete operations like RPC calls when handling the requests. Latency data is reported on a per URL basis, letting you focus on the operations that are showing the most latency. Cloud Trace can help you identify changes in performance. Cloud Trace automatically creates a daily report that compares the previous day's performance with the performance from the same day of the previous week for the top endpoints. You can also create a custom analysis report and select which traces are included in the report. There are two ways to send trace data to CloudTrace. The first is automatic tracing. Some configurations support automatic tracing. Latency data for incoming and outgoing HTTP requests from Cloud Run services and functions is automatically collected. However, latency data within the services is not collected. You can also instrument the application for tracing,

### [video_transcript] Video 8RLZ9BzashQ
Source: https://www.youtube.com/watch?v=8RLZ9BzashQ
Time: 111.46-221.86s | https://www.youtube.com/watch?v=8RLZ9BzashQ&t=111s
ID: `ad8c9b072ed81883` | Provenance: `whisper_hq`

which provides more detailed information than is collected for automatic tracing. You may choose to instrument applications that are running on Cloud Run. When it's available for your language, OpenTelemetry and the associated Cloud Trace Exporter are the recommended solution. You can also write custom methods to send tracing data by using the Cloud Trace API or use the Cloud Trace client libraries. A tracing client collects timing data and sends it to Cloud Trace. You then use the Google Cloud Console to view and analyze the data. A trace describes the time that it takes to complete a single operation. A span describes the time that it takes to complete a sub-operation within the trace. A trace consists of one or more spans. Visualization of traces and spans can help you track down performance issues in your applications. The Trace Explorer page lets you find and examine individual traces in detail. The scatter plot displays a dot for each request in the selected time interval. The X-Y coordinates for a request correspond to the time and latency of the request. You can filter the shown requests by request attributes like methods or status codes. To explore a trace, you click a dot in the scatter plot. The trace details pane displays details about this trace and the spans contained within the trace. The dots on a span indicate events that were annotated during completion of the span sub operation. The visual indication of latency can help you determine which parts of your application are causing the performance issues. Understanding the performance of production systems is notoriously difficult. Attempting to measure performance in test environments often fails to replicate the characteristics of the production environment.

### [video_transcript] Video 8RLZ9BzashQ
Source: https://www.youtube.com/watch?v=8RLZ9BzashQ
Time: 222.74-240.84s | https://www.youtube.com/watch?v=8RLZ9BzashQ&t=222s
ID: `a1126def0b87f46f` | Provenance: `whisper_hq`

Cloud Profiler is a statistical low-overhead profiler that continuously gathers CPU usage and memory allocation information from your production applications. Cloud Profiler attributes that information to the source code that generated it, which helps you identify the parts of your application that are consuming the most resources.

## 51. Lab overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685736, https://www.youtube.com/watch?v=TovE-3zZPt8

### [page] Monitoring and performance tuning - Lab overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685736
ID: `2531111d346bbb10` | Provenance: `extracted_page`

# Monitoring and performance tuning - Lab overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685736

Previous

Mark as completed
Next

### [video_transcript] Video TovE-3zZPt8
Source: https://www.youtube.com/watch?v=TovE-3zZPt8
Time: 0.18-15.56s | https://www.youtube.com/watch?v=TovE-3zZPt8&t=0s
ID: `b687238ed892909c` | Provenance: `whisper_hq`

In this lab, deploying and maintaining your application, you containerize your Bookshelf application and deploy it to Cloud Run. You also explore tools in Google Cloud Observability that can help you maintain the health of your application.

## 52. Developing Applications on Google Cloud: Deploying and Maintaining Your Application (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/874/labs/685737

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `fb001cc48e570486` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/874/labs/685737

#### Checkpoints

Set up the Python application and necessary resources

Check my progress

/ 40

Containerize and publish the application to Artifact Registry

Check my progress

/ 10

Deploy the app to Cloud Run

Check my progress

/ 10

Find the issue and fix the application

Check my progress

/ 30

Add Error Reporting to the application

Check my progress

/ 10

Set up the Python application and necessary resources

Check my progress

/ 40

Containerize and publish the application to Artifact Registry

Check my progress

/ 10

Deploy the app to Cloud Run

Check my progress

/ 10

Find the issue and fix the application

Check my progress

/ 30

Add Error Reporting to the application

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview) provides a single location for storing and managing your packages and [Docker](https://www.docker.com/) container images.

[Cloud Build](https://cloud.google.com/build/docs/overview) is a service that executes your builds on Google Cloud.

[Cloud Run](https://cloud.google.com/run/docs/overview/what-is-cloud-run) is a managed compute platform that lets you run containers on Google's scalable infrastructure.

[Google Cloud Observability](https://cloud.google.com/products/operations) provides integrated monitoring, logging, and tracing managed services for applications.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `56203b94e993b795` | Provenance: `extracted_page`

[Cloud Client Libraries](https://cloud.google.com/apis/docs/client-libraries-explained) are the recommended method for calling Google Cloud APIs from your applications. Cloud Client Libraries use the natural conventions and style of the programming language that you're using for your application. Cloud Client Libraries handle low-level communication with the server, including authentication and retry logic.

Google APIs use the [OAuth 2.0](https://developers.google.com/identity/protocols/oauth2) protocol for authentication and authorization.

[Secret Manager](https://cloud.google.com/secret-manager/docs/overview) lets you store API keys, passwords, certificates, and other sensitive data as binary blobs or text strings.

In this lab, you run a [Python](https://www.python.org/) application in Cloud Shell, and then deploy the application to Cloud Run. You work through issues that arise when the application is moved to Cloud Run, and explore application development features of Google Cloud's operations suite.

### What you will learn

In this lab, you learn how to perform the following tasks:

- Containerize and publish a Python web application to Artifact Registry.
- Deploy a containerized application to Cloud Run.
- Use logs to debug application issues.
- Add Error Reporting to an application.

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `6dfe02d6b138fbc0` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the Sign in page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `258370cc31140230` | Provenance: `extracted_page`

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `02664e4f1ac07e57` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Set up the Python application and necessary resources

In this task, you download the Python application and create the resources used by the current version of the app.

**Note:** For most languages, indentation is used to make code more readable. Python uses indentation to indicate a block of code, so indentation must be correct. The number of spaces used for indentation must be consistent. Mixing spaces and tabs for indentation can also cause issues. **This lab uses four spaces for Python indentation.**

### Create the Firestore database

1. To create the [Firestore](https://cloud.google.com/firestore/docs/) database, in Cloud Shell, run the following command:

gcloud firestore databases create --location={{{ project\_0.default\_region | region }}}

The Firestore database is used to store book and user profile data.
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the Cloud Storage bucket with the correct permissions

1. To create the [Cloud Storage](https://cloud.google.com/storage/docs/) bucket, run the following command:

gcloud storage buckets create gs://${GOOGLE\_CLOUD\_PROJECT}-covers --location={{{ project\_0.default\_region | region }}} --no-public-access-prevention --uniform-bucket-level-access

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `394a25a56d5f589d` | Provenance: `extracted_page`

The Cloud Storage bucket is used to store book cover images. The bucket has [uniform bucket level access](https://cloud.google.com/storage/docs/uniform-bucket-level-access) and does not use [public access prevention](https://cloud.google.com/storage/docs/public-access-prevention).

**Note:** If the command fails and the error indicates that the account does not have any valid credentials, try the command again. The permissions for the Google Skills student account might not have propagated yet.
2. To make all objects in the bucket publicly readable, run the following command:

gcloud storage buckets add-iam-policy-binding gs://${GOOGLE\_CLOUD\_PROJECT}-covers --member=allUsers --role=roles/storage.legacyObjectReader

### Create the OAuth consent screen

When you use OAuth 2.0 for authorization, your app requests one or more scopes of access from a Google Account. Google displays a consent screen to the user to capture the user's consent to share data with the application.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **APIs & Services > OAuth consent screen**.
2. Click **Get Started**.
3. For **App name**, enter **Bookshelf**.
4. For **User support email**, select the student email.
5. Click **Next**.
6. For **Audience**, select **Internal**, and then click **Next**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `fe2e9180799e1117` | Provenance: `extracted_page`

Users with access to the project will be able to log in to the app.
7. In the lab instructions panel, copy the **Username**.
8. For **Email addresses**, paste the copied username, and then click **Next**.
9. Enable the checkbox to agree to the user data policy, and then click **Continue**.
10. Click **Create**.
11. In the navigation menu, click **Branding**.
12. Click **+ Add Domain**.
13. In the **Authorized domains** section, for **Authorized domain 1**, enter **cloudshell.dev**.
14. Click **Save**.
15. In the navigation menu, click **Data Access**.
16. Click **Add or Remove Scopes**.
17. At the beginning of the list, select the box next to **openid**.
18. For **Filter**, enter **userinfo.profile**, press ENTER, and then select the box next to the `.../auth/userinfo.profile` scope.
19. For **Filter**, clear the `userinfo.profile` filter, enter **contacts**, press ENTER, and then select the box for the `.../auth/contacts` scope.
20. Click **Update**.

You should see two non-sensitive scopes (openid and userinfo.profile), and one sensitive scope (contacts).
21. Click **Save**.

### Create the OAuth 2.0 credentials

1. In the navigation menu, click **Clients**, and then click **+ Create Client**.
2. For **Application type**, select **Web application**.
3. For **Name**, enter **Bookshelf**.
4. For **Authorized redirect URIs**, click **+ Add URI**.

The URI specified here will be used when Google redirects the browser back to the application after capturing user consent.
5. To get the redirect URI, in Cloud Shell, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `c32d4d6f3200b9ec` | Provenance: `extracted_page`

echo "https://8080-${WEB\_HOST}/oauth2callback"
6. Copy the URI that was created by the echo command, and then, for **URIs 1**, paste in the URI.
7. Click **Create**.
8. Click **Download JSON**, and then save the client secret JSON to your local machine.

The client secret file will be used to verify your app with Google.
9. Click **OK**.
10. In Cloud Shell, click **More** () on the Cloud Shell toolbar, and then click **Upload**.
11. Click **Choose Files**, and select the client secret JSON file, and then click **Open**.
12. Click **Upload**.

The client secret JSON file is now available in the home directory. The contents of this file will be used during the OAuth process.

### Store client secret JSON in Secret Manager

Secret Manager is a secure and recommended place to store the client secret JSON file.

1. The Secret Manager API is pre-enabled in your lab environment. To verify it is enabled, in Cloud Shell, run the following command:

gcloud services list --enabled --filter="name:secretmanager.googleapis.com"
2. To rename the client secret file, run the following command:

mv ~/client\_secret\*.json ~/client\_secret.json
3. To create the secret, run the following command:

gcloud secrets create bookshelf-client-secrets --data-file=$HOME/client\_secret.json

There is now a secret named `bookshelf-client-secrets` that can be accessed from your application.
4. To create a secret for the Flask secret key, run the following command:

tr -dc A-Za-z0-9 </dev/urandom | head -c 20 | gcloud secrets create flask-secret-key --data-file=-

This command creates a random 20 character alphanumeric password, and then stores it in a secret named `flask-secret-key`.

### Copy the Python code to Cloud Shell

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `484d6366ee91cdaa` | Provenance: `extracted_page`

1. To copy the Python code from a Cloud Storage bucket into the home directory, run the following command:

gcloud storage cp gs://cloud-training/devapps-foundations/code/lab3/bookshelf.zip ~ && unzip ~/bookshelf.zip -d ~ && rm ~/bookshelf.zip
2. To check the contents of the bookshelf directory, run the following command:

cd ~
   ls -R bookshelf

You should see a list that contains seven Python files, a requirements file, and six template files:

bookshelf:
   booksdb.py main.py oauth.py profiledb.py requirements.txt secrets.py storage.py templates translate.py
   bookshelf/templates:
   base.html error.html form.html list.html profile.html view.html

### Install the required dependencies

1. To list the dependencies in the requirements file, run the following command:

cat ~/bookshelf/requirements.txt

The requirements file specifies the following dependencies:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `113c7abe9717bb10` | Provenance: `extracted_page`

- [Flask](https://pythonbasics.org/what-is-flask-python/): a web framework module used to design Python web applications
   - [Gunicorn](https://gunicorn.org/): a Python HTTP server that runs on Linux
   - [Cloud Logging](https://cloud.google.com/logging): used to log information from the application
   - [Firestore](https://cloud.google.com/firestore/docs/): a fast, fully managed, serverless, NoSQL document database built for ease of application development
   - [Cloud Storage](https://cloud.google.com/storage/docs/): Google Cloud's unified object storage
   - [Secret Manager](https://cloud.google.com/secret-manager/docs/overview): secure storage for sensitive data
   - [Google support for OAuth 2.0](https://developers.google.com/identity/protocols/oauth2): authentication and authorization for Google APIs
   - [Cloud Translation API](https://cloud.google.com/translate/docs/overview): API to detect language of text and translate text to other languages
2. To install the dependencies in the requirements file, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

[pip](https://pypi.org/project/pip/) is the package installer for Python. This `pip3` command installs the packages specified in the *requirements.txt* file for use with Python version 3.

### Test the application

1. To start the HTTP server, run the following command:

cd ~/bookshelf; EXTERNAL\_HOST\_URL="https://8080-${WEB\_HOST}" ~/.local/bin/gunicorn -b :8080 main:app

There is an environment variable being passed in to the application:

- `EXTERNAL_HOST_URL` specifies the scheme and hostname that should be used in the callback URL.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `59a33d06f2ad7746` | Provenance: `extracted_page`

The application is now hosted on port 8080.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. This page displays a list of all existing books. There are no books yet.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
3. Right-click this *Wizard of Oz* book cover image, and save it to your computer as `oz.png`:
4. Click **+ Add book**.

You must be logged-in to add a book, so you're asked to choose an account for signing in with Google:
5. Click the student email, and then click **Continue**.
6. Click **Allow**.
7. Enter the following information into the form:

| Field | Value |
   | --- | --- |
   | Title | Wonderful Wizard of Oz |
   | Author | Frank L. Baum |
   | Date Published | 1900 |
   | Description | There's no place like home! |
8. For **Cover Image**, click **Choose File**.
9. Select the file that you downloaded (oz.png), and click **Open**.
10. Click **Save**.

You're returned to the view page, and your book details are shown. The book details are stored in the Firestore database, and the cover image is stored in Cloud Storage.
11. Click the email address.

The profile is displayed. The language select control should show `English`.
12. Change the **Preferred Language** to **Spanish**, and then click **Save**.
13. Click the *Wonderful Wizard of Oz* book.

The view page now contains both the original English description and the Spanish translation.
14. In Cloud Shell, to quit the application, press CTRL+C.

To verify the objective, click **Check my progress**.
Set up the Python application and necessary resources.

## Task 2. Containerize and publish the application to Artifact Registry

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `0e5183c62c79e9e4` | Provenance: `extracted_page`

In this task, you use Cloud Build to containerize the application and publish it to Artifact Registry.

### Create the repository

1. To create the [Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview) repository, in Cloud Shell, run the following command:

gcloud artifacts repositories create app-repo \
   --repository-format=docker \
   --location={{{ project\_0.default\_region | region }}}

The repository will hold your application container.
2. To show the repository details, run the following command:

gcloud artifacts repositories describe app-repo \
   --location={{{ project\_0.default\_region | region }}}

### Build, containerize, and publish the application

You can create your own [Dockerfile](https://docs.docker.com/engine/reference/builder/) to package your application into a Docker image, but [Cloud Build](https://cloud.google.com/build/docs/overview) can use [buildpacks](https://cloud.google.com/docs/buildpacks/overview) to build the container for you.

1. To build the application using Cloud Build, run the following command:

gcloud builds submit \
   --pack image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
   ~/bookshelf

**Note:** If an error indicates that permission was denied, the required permissions for Cloud Build may not have propagated yet. Retry the command until the permissions propagate and the build completes. It may take a couple of minutes.

The command builds the Docker image of the code in the `~/bookshelf` directory and stores it in the *app-repo* repository in Artifact Registry.
2. To see the list of builds, run the following command:

gcloud builds list

The *bookshelf* build is listed.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `3284945ba1c6da1c` | Provenance: `extracted_page`

To verify the objective, click **Check my progress**.
Containerize and publish the application to Artifact Registry.

## Task 3. Deploy the app to Cloud Run and test the application

In this task, you deploy the application to Cloud Run and then test the application in Cloud Run.

### Deploy the app to Cloud Run

1. To deploy the application to [Cloud Run](https://cloud.google.com/run/docs/overview/what-is-cloud-run), run the following command:

gcloud run deploy bookshelf \
   --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
   --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
   --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT}

**Note:** The **EXTERNAL\_HOST\_URL** environment variable is no longer needed.
2. If you're asked to enable APIs, enter `y`.

The command deploys the image you just built to Cloud Run. You specify that unauthenticated calls are allowed because users only need to log in when they want to create, modify, or delete books. The `GOOGLE_CLOUD_PROJECT` environment variable is provided to the application because it is not available in Cloud Run by default.

Cloud Run deploys the application.

**Note:** If you get an error indicating that run.googleapis.com cannot be accessed, the API enablement may not have propagated to Cloud Run yet. Repeat the Cloud Run command until it works.
3. To get the application URL, run the following command:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"
4. Click the link created by the previous command.

A new tab should open and the message "Service Unavailable" (or another error) is shown.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `3bdb3457f8b295ff` | Provenance: `extracted_page`

The application is not running correctly: You must determine why.

To verify the objective, click **Check my progress**.
Deploy the app to Cloud Run.

## Task 4. Find the issue and fix the application

In this task, you use logs to help fix the issue.

### Find the issue by using the logs

When you encounter an issue with your application, logs in [Cloud Logging](https://cloud.google.com/logging) can often help you fix the issue.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **Cloud Run**.
2. Click **bookshelf**, and then click the **Logs** tab.

The logs are specific to the Bookshelf application on Cloud Run. If you look through the logs, you should see a `permission denied` error for `secretmanager.versions.access`.

When the app is running in Cloud Shell, the application is using the credentials of the logged-in user. Your student user can access items in [Secret Manager](https://cloud.google.com/secret-manager/docs/overview), write files to Cloud Storage, and call the Translation API.

Unless you supply a service account, Cloud Run applications use the [Compute Engine default service account](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account). This default service account does not have those permissions.

It is a best practice to create a service account specific to your application, attach it to the application, and then provide the correct permissions to the service account.

### Configure the service account and redeploy

1. The `bookshelf-run-sa` service account has been pre-created for the application. To verify the service account in Cloud Shell, run the following command:

gcloud iam service-accounts describe bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `27e4a93a8a351324` | Provenance: `extracted_page`

You haven't added any permissions yet. To determine the correct role to add, you can look at the [IAM basic and predefined roles reference](https://cloud.google.com/iam/docs/understanding-roles). The [Secret Manager roles](https://cloud.google.com/iam/docs/understanding-roles#secret-manager-roles) include the *Secret Manager Secret Accessor* role, which should provide the minimal permissions for accessing secrets.

**Note:** You can use an iterative process to determine the permissions to add until the application runs correctly. For this lab, you will grant the required permissions to the service account without going through this process.
2. To add the required roles, run the following commands:

gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/secretmanager.secretAccessor" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudtranslate.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/datastore.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/storage.objectUser" \
   --condition=None

The permissions are for the Secret Manager, the Cloud Translation API, Firestore, and Cloud Storage.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `8657a0f3481e3a10` | Provenance: `extracted_page`

The running application will not immediately pick up the permissions, but it will within a few minutes. To avoid the delay, the app can be redeployed.
3. To redeploy the application with a service account, run the following command:

gcloud run deploy bookshelf \
   --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
   --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
   --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT} \
   --service-account=bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com
4. To open the application, run the following command, and then click the link:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"

You may see an error. This error occurs because the permissions for the service account may have not yet propagated.

If you look at the Bookshelf logs for the Cloud Run service, you can see errors, which may include **Missing or insufficient permissions**. The app will fail until the permissions are propagated and the service account can call the required Google Cloud services.
5. Until the app successfully opens, close the application tab, and click the generated URL again.

When the permissions have been propagated, the familiar **Books** page will be displayed.

### Test and fix OAuth

1. In the application, click **Login**.

The login fails.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `bc5d6dad95fce7b2` | Provenance: `extracted_page`

The error message indicates that access is blocked, the app sent an invalid request, and the error is a redirect URI mismatch. This error is occurring because the OAuth configuration is only set up for running in `cloudshell.dev`, not the Cloud Run service URL.
2. In the Google Cloud console, select the **Navigation menu** (), then select **APIs & Services > OAuth consent screen**, and then select **Branding**.
3. Click **+ Add Domain**.
4. In Cloud Shell, run the following command:

echo "bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"

The command builds the application's URL without the `https://`.
5. Copy the domain name into the clipboard, and then paste it in **Authorized domain 2**.
6. Click **Save**.
7. In the navigation menu, select **Clients**.
8. In **OAuth 2.0 Client IDs**, click **Bookshelf**.
9. For **Authorized redirect URIs**, click **+ Add URI**.
10. To get the redirect URI, in Cloud Shell, run the following command:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app/oauth2callback"
11. Copy the URI that was created by the echo command, and then, for **URIs 2**, paste in the URI.
12. Click **Save**.

The secret is only loaded once for the application, so you need to redeploy the application.
13. For your fix to take effect, redeploy the app with the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `1baa7ae56101dcdc` | Provenance: `extracted_page`

gcloud run deploy bookshelf \
    --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
    --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
    --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT} \
    --service-account=bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com
14. When the application is deployed, run the following command, and then click the generated URL:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"

The application is up and running.
15. In the application, click **Login**, and then log the user in by providing consent.

The email address is now a link.
16. Click the email address.

The preferred language is still Spanish.

To verify the objective, click **Check my progress**.
Fix the application.

## Task 5. Explore features of Google Cloud Observability

In this task, you explore some of the features of Google Cloud Observability that can be used to maintain the health of your application.

### Add Error Reporting to the application

[Error Reporting](https://cloud.google.com/error-reporting/docs/grouping-errors) aggregates errors in your running cloud services.

1. To add the required role to the service account, in Cloud Shell, run the following command:

gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/errorreporting.writer" \
   --condition=None
2. In Cloud Shell, in a file editor, open the `~/bookshelf/requirements.txt` file.
3. Add the following line:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `15815330eae02e78` | Provenance: `extracted_page`

google-cloud-error-reporting==1.12.0

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
   google-api-python-client==2.178.0
   google-auth==2.40.3
   google-auth-oauthlib==1.2.2
   google-cloud-translate==3.21.1
   google-cloud-error-reporting==1.12.0
4. Save the file.
5. To install the updated dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user
6. In a file editor, open the file `~/bookshelf/main.py`.
7. On the line after the `cloud_logging` import statement, add the following code:

from google.cloud import error\_reporting
8. After the `/profile` endpoint, add the following code:

@app.route('/raiseerror')
   def raise\_error():
   """
   Manually raise an error.
   """
   log\_request(request)
   print('raise\_error()')
   error\_client = error\_reporting.Client()
   error\_message = 'Intentionally Created Error'
   error\_client.report(
   message=error\_message,
   http\_context=error\_reporting.build\_flask\_context(request),
   )
   session['error\_message'] = f"{error\_message}"
   return redirect(url\_for('.error'))

Calling the `/raiseerror` endpoint will simulate an error by raising an error to Error Reporting and redirecting to the error page.
9. Save the file.
10. To build and redeploy the application, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `b7072e613bdbd4c2` | Provenance: `extracted_page`

gcloud builds submit \
    --pack image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
    ~/bookshelf
    gcloud run deploy bookshelf \
    --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
    --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
    --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT} \
    --service-account=bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com
11. When the application is deployed, run the following command, and then click the generated URL:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"
12. Add `/raiseerror` to the end of the URL, and then press ENTER.

You're redirected to the application error page, with the error `Intentionally Created Error`.
13. Replace `error` with `raiseerror` in the URL, and then press ENTER.

You're redirected to the application error page again. You will look at these errors in a later step.

To verify the objective, click **Check my progress**.
Add Error Reporting to the application.

### Explore the Cloud Run service details page

The Cloud Run service details page contains built-in dashboards that will help you manage your service.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **Cloud Run**.
2. Click **bookshelf**.

The **Metrics** tab is shown.
3. Click **Last 1 day**, and then select **Last 1 hour**.

The Metrics tab shows a list of service invocations that have happened over the past hour, and graphs of metrics that are automatically collected.
4. Click the **Logs** tab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `b75de8f7cef2bea5` | Provenance: `extracted_page`

All logs for the Cloud Run service can be explored on this tab.

### Explore Cloud Logging

1. On the Google Cloud console title bar, in the **Search** field, type **Logging**, click **Search**, and then click **Logging**.

All logs are accessible here.
2. From the **All resources** dropdown menu, select **Cloud Run Revision**, then click **Apply**.

All Cloud Run logs are shown here. You can filter by service name or revision name.
3. For **Severity**, click **Error**.

The errors raised in the application are shown here. If you had more applications, using more services, it would be difficult to distinguish the different sources of errors from this view.

### Explore Error Reporting

1. On the Google Cloud console title bar, in the **Search** field, type **Error Reporting**, click **Search**, and then click **Error Reporting**.

Errors are grouped on this page. Many of the errors were automatically created when the Python application in Cloud Run crashed. The manually raised error is also shown.
2. Click **1 hour**.
3. Click **Intentionally Created Error**.

Similar errors are grouped here. Grouping errors can help you debug issues.
4. On one of the samples, click **View Logs**.

This link takes you back to Cloud Logging to this log entry. You can pin a logged error and explore logs that happened around the same time.

**Note:** In a real application, you should try to log any errors and information that might help you track down issues you encounter.

## Congratulations!

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `a2743afbc886ec44` | Provenance: `extracted_page`

You successfully containerized and deployed an application to Cloud Run, and debugged issues that arose. You granted required roles to the service account and updated the OAuth configuration to support both local and Cloud Run deployment. You added Error Reporting to the application, and then explored the application development features of Google Cloud Observability.

### Next Steps/Learn More

- Learn more about [application development](https://cloud.google.com/learn/training/application-development) on Google Cloud.
- Explore the [Google for Developers YouTube channel](https://www.youtube.com/@GoogleDevelopers).

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 53. Quiz: Monitoring and performance tuning (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/874/quizzes/685738

### [page] Monitoring and performance tuning - Quiz: Monitoring and performance tuning | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/quizzes/685738
ID: `d3b1677e9b2ad3e3` | Provenance: `extracted_page`

# Monitoring and performance tuning - Quiz: Monitoring and performance tuning | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/quizzes/685738

### Quiz: Monitoring and performance tuning

Previous

Next

## 54. Summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/874/video/685739, https://www.youtube.com/watch?v=4vEhStsM77s

### [page] Monitoring and performance tuning - Summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685739
ID: `0c4d14dce1cfa7d0` | Provenance: `extracted_page`

# Monitoring and performance tuning - Summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685739

Previous

Mark as completed
Next

### [video_transcript] Video 4vEhStsM77s
Source: https://www.youtube.com/watch?v=4vEhStsM77s
Time: 0.11-41.87s | https://www.youtube.com/watch?v=4vEhStsM77s&t=0s
ID: `09cedbd2f95d72dc` | Provenance: `whisper_hq`

The services in Google Cloud Observability help you manage your running services and applications. Cloud monitoring can identify trends and help you fix issues in your applications. It's recommended that you monitor the four golden signals for your applications, latency, traffic, errors, and saturation. Logs in Cloud Logging can help you to understand the current state of your application. You can use error reporting to analyze and aggregate the crashes in your running cloud services. Cloud Trace and Cloud Profiler are used to analyze and improve the performance of your applications in production environments.

## 55. Course resources (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/874/documents/685740

### [page] Course resources - Course resources | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/documents/685740
ID: `8e559dee9b66075a` | Provenance: `extracted_page`

# Course resources - Course resources | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/documents/685740

Download document

Previous

Next

### [recovered_document] document: 685740
Source: https://partner.skills.google/paths/82/course_templates/874/documents/685740
ID: `12fa5142a747a14b` | Provenance: `recovered_local_resource`

## Page 1

Developing

Applications

with

Google

Cloud:

Foundations

Course

Resources

____

Access

the

following

PDF

documents

to

view

the

lecture

content

for

this

course.

Note

that

documentation

and

resource

links

referenced

in

the

videos

can

be

accessed

in

these

documents.

Module

0:

Course

introduction

Module

1:

Best

practices

for

cloud

application

development

Module

2:

Getting

started

with

Google

Cloud

development

Module

3:

Data

storage

options

Module

4:

Handling

authentication

and

authorization

Module

5:

Adding

intelligence

to

your

application

Module

6:

Deploying

applications

Module

7:

Compute

options

for

your

application

Module

8:

Monitoring

and

performance

tuning

