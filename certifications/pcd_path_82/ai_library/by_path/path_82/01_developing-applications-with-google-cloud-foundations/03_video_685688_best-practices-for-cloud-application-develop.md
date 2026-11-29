# Best practices for cloud application development (2)

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685688` (kind: `video`, order: 3)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685688, https://www.youtube.com/watch?v=474lGaf7BN8

## [page] Best practices for cloud application development - Best practices for cloud application development (2) | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685688
ID: `a66213e499b3429b` | Provenance: `extracted_page`

# Best practices for cloud application development - Best practices for cloud application development (2) | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685688

Previous

Mark as completed
Next

## [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 0.02-119.12s | https://www.youtube.com/watch?v=474lGaf7BN8&t=0s
ID: `86315b4f2c6b8701` | Provenance: `whisper_hq`

Caching content can improve application performance and lower network latency. Cache application data that is frequently accessed, or that is computationally intensive to calculate each time. When a user requests data, the application component should check the cache first. If data exists in the cache, the application should return the previously cached data. If the data is not in the cache or has expired, the application should retrieve the data from back-end data sources and recompute results. The application should also update the cache with the new value. MemoryStore is Google Cloud's fully managed in-memory service for caching using Redis or Memcached. In addition to caching application data in a cache, you can also use a Content Delivery Network, or CDN, to cache web content. Cloud CDN uses Google's global edge network to serve content closer to users, which accelerates your websites and applications. Static content can be served from cloud storage buckets, services and functions running on Cloud Run, or Compute Engine virtual machine instance groups. Implement API gateways to make backend functionality available to consumer applications. Apigee is a platform for developing and managing APIs. By fronting services with a proxy layer, Apigee acts as a facade for your backend service APIs and provides security, rate limiting, quota, analytics, and more. If you have legacy applications that cannot be refactored and moved to the cloud, consider implementing APIs. Each consumer can then invoke these modern APIs to retrieve information from the backend instead of implementing functionality to communicate by using outdated protocols and disparate interfaces. You can minimize your effort for user administration by delegating identity management.

## [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 119.12-239.41s | https://www.youtube.com/watch?v=474lGaf7BN8&t=119s
ID: `6a26885af9665148` | Provenance: `whisper_hq`

You can delegate user authentication to Google or other external providers like Facebook or GitHub. Identity Platform provides a drop-in, customizable authentication service for users to sign up and sign in. In addition to external providers, Identity Platform supports other authentication methods like email password, SAML, OpenID Connect, and multi-factor authentication. Firebase Authentication with Identity Platform provides backend services, easy-to-use SDKs, and ready-made UI libraries to authenticate users to your app. With Federated Identity Management, you do not need to implement, secure, and scale a proprietary solution for authenticating users. Treat your logs as event streams. Logs constitute a continuous stream of events that keep occurring as long as the application is running. Do not manage log files in your application. Instead, write to an event stream like standard out and let the underlying infrastructure collate all events for later analysis and storage. With this approach, you can set up logs-based metrics and trace requests across different services in your application. Logging by writing to standard out works especially well for serverless compute options like Cloud Run. With Google Cloud Observability, you can set up error reporting, logging, and logs-based metrics, and monitor applications running in a multi-cloud environment. Implement a strong DevOps model with automation by using CI-CD pipelines. Automation helps you increase release velocity and reliability. With a robust CI-CD pipeline, you can test and roll out changes incrementally instead of making large releases with multiple changes. This approach enables you to lower the risk of regressions, debug issues quickly, and roll back to the last stable build if necessary.

## [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 239.41-357.23s | https://www.youtube.com/watch?v=474lGaf7BN8&t=239s
ID: `5d3bbc1130087730` | Provenance: `whisper_hq`

CI is continuous integration, and CD is continuous delivery or continuous deployment. In a continuous integration system, developers commit code changes made in their own feature branch into a shared branch in a code repository. When an update is made, the application build is triggered, and automated testing confirms that the new update hasn't broken existing unit and integration tests. In a continuous delivery system, the code change validated during continuous integration is automatically stored in a code repository. This validated code base is ready to be deployed to production by the operations team. Continuous deployment takes this one step further by automatically deploying the validated changes to production. Only a failed test prevents the change from being deployed to production. Continuous deployment means that changes and fixes are available in production faster. In automated deployments, reduce the work of your operations team. There is no manual process for validating the release to production though, so your application, tests, and CI-CD pipeline must be well designed to prevent issues in production. When you create a CI-CD pipeline in Google Cloud, Cloud Build can detect repository commits, trigger a build, and run unit tests. The build system produces deployment artifacts that can be stored in Artifact Registry. Cloud Deploy can automatically trigger the deployment of builds to test environments or directly to production. You can automatically execute integration, security, and performance tests, and then deploy successful builds to your production environment. When rolling out builds to the production environment, consider performing blue-green deployments or canary testing.

## [video_transcript] Video 474lGaf7BN8
Source: https://www.youtube.com/watch?v=474lGaf7BN8
Time: 357.23-425.63s | https://www.youtube.com/watch?v=474lGaf7BN8&t=357s
ID: `a29c9899f051b5c9` | Provenance: `whisper_hq`

These types of deployment strategies help ensure that unexpected issues with the new build do not affect most users. using the Strangler pattern when re-architecting or migrating large applications. In the early phases of migration, you might replace smaller components of the legacy application with newer application components or services. You can incrementally replace more features of the original application with new services. A Strangler facade can receive requests and direct them to the old application or new services. As your implementation evolves, the legacy application is strangled by the new services and no longer required. This approach minimizes risk by allowing you to learn from each service implementation without affecting business-critical operations. The term strangler comes from strangler vines. The vines seed and start growing on the upper branches of fig trees, gradually enveloping the tree. As you create your own applications in the cloud, always consider these best practices. By following best practices of cloud development, you will set up your applications for success.

