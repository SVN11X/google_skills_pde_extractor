# Best practices for cloud application development (1)

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685687` (kind: `video`, order: 2)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685687, https://www.youtube.com/watch?v=zYerAL_nw2U

## [page] Best practices for cloud application development - Best practices for cloud application development (1) | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685687
ID: `29cd9738387626c7` | Provenance: `extracted_page`

# Best practices for cloud application development - Best practices for cloud application development (1) | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685687

Previous

Mark as completed
Next

## [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 0.3-121.16s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=0s
ID: `0d3af2ec8dab4d5e` | Provenance: `whisper_hq`

Welcome to Developing Applications with Google Cloud Foundations, Module 1, Best Practices for Cloud Application Development. Before we discuss the details of Google Cloud Application Development, we look at some best practices for application development in the cloud. Applications that run in the cloud must be built to handle global reach. Your application should be responsive and accessible to users across the world. Scalability and High Availability Your application should be able to handle high traffic volumes reliably. The application architecture should use the capabilities of the underlying cloud platform to scale elastically in response to changes in load. Security Your application and the underlying infrastructure should implement security best practices. Depending on the use case, you might be required to isolate your user data in a specific region for security and compliance reasons. Here are some best practices for managing your application code and environment. First, store your code in a code repository in a version control system such as Git. Using a code repository will enable you to track changes to your source code and set up systems for continuous integration and delivery. Second, do not store external dependencies such as JAR files or external packages in your code repository. Instead, depending on your application platform, explicitly declare your dependencies with their versions and install them by using a dependency manager. For example, in a Node.js application, you can declare your application dependencies in a package.json file and later reinstall them by using the npm install command. Third, separate your configuration settings from your code. Do not store configuration settings as constants in your source code.

## [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 122.2-237.1s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=122s
ID: `24b0eee8374cc67d` | Provenance: `whisper_hq`

Instead, specify configuration settings as environment variables. Passing configuration by using environment variables lets you modify settings between development, test, and production environments, which ensures that the tested code is used in production. application. Instead of implementing a monolithic application, consider implementing or refactoring your application as a set of microservices. Most applications are changed significantly over time. In a monolithic application, the codebase might become bloated. It can be difficult to determine all code that needs to change when implementing a new feature. Packages or components of the application can have tangled dependencies. The entire application must be deployed and tested, even if a change is only made to a small part of the codebase. Monolithic applications increase the effort and risk when feature changes and bug fixes are done. Microservices let you restructure your application components in relation to your business boundaries. Refactoring a monolithic application into microservices may require significant time and effort, but the benefits gained can be worth the cost. The codebase for each microservice is modular. It's easy to determine where the code needs to be changed. Each service can be updated, tested, and deployed independently, without requiring its customers to change simultaneously. Each service can be scaled independently, depending on the load. Ensure that you evaluate the costs and benefits of optimizing and converting a monolithic application into one that uses a microservices architecture. Cloud operations can have unpredictable response times and can make your application seem slow. Keep the operations that happen in the user thread at a minimum. Perform back-end operations asynchronously.

## [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 237.1-351.34s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=237s
ID: `8492dde46016abb1` | Provenance: `whisper_hq`

Use event-driven processing where possible. For example, if your application processes uploaded images, you can use a cloud storage bucket to store the uploaded images. You can then implement a function or service in Cloud Run that is triggered whenever a new image is uploaded. The function processes the image and uploads the results to a different cloud storage location. Design application components so that they are loosely coupled at runtime. Tightly coupled components can make an application less resilient to failures, spikes in traffic, and changes to services. An event or message queue can be used to implement loose coupling, perform asynchronous processing, and buffer requests if traffic spikes. You can use an event arc trigger as an event queue or a PubSub topic as a message queue. The order and inventory services are loosely coupled, which allows them to operate independently. In the context of HTTP API payloads, customers of HTTP APIs should bind loosely with the publishers of the API. In the example, the email service retrieves information about each customer from the customer service. The customer service returns the name, age, and email address to the customer in its payload. To send an email, the email service should only reference the name and email fields in the payload. It should not attempt to bind with all fields in the payload. This method of loosely binding fields allows the publisher to evolve the API and add fields to the payload in a backward-compatible manner. Implement application components so that they do not store state internally or share state. Accessing a shared state is a common bottleneck for scalability. Design each application component so that it focuses on compute tasks only.

## [video_transcript] Video zYerAL_nw2U
Source: https://www.youtube.com/watch?v=zYerAL_nw2U
Time: 351.44-457.66s | https://www.youtube.com/watch?v=zYerAL_nw2U&t=351s
ID: `eddbce1322f0bb96` | Provenance: `whisper_hq`

This approach allows you to use a worker pattern to add or remove additional instances of the component for scalability. Application components should start up quickly to enable efficient scaling and then shut down gracefully when they receive a termination signal. For example, if traffic to your application can vary significantly, you can use Cloud Run for your application and scale capacity based on traffic. The Cloud Run services process the incoming requests but don't store or share state, so they can be shut down easily when traffic is reduced. Data should be persisted in a separate database like Firestore. When accessing services and resources in a distributed system, applications need to be resilient to temporary and long-lasting errors. Resources can sometimes become unavailable due to transient network errors. In this case, applications should implement retry logic with exponential backoff and fail gracefully if the errors persist. Exponential backoff helps ensure that that applications don't make the problem worse by overloading the back end or network. The cloud client libraries retry failed requests automatically. When services are down with long-lasting errors, the application should not generate traffic or waste CPU cycles attempting to retry their request. In this case, applications should implement a circuit breaker and handle the failure gracefully. For errors that are propagated back to the user, consider degrading the application gracefully instead of explicitly displaying the error message. For example, if the recommendation engine is down, consider hiding the recommendation section instead of displaying error messages every time the page is displayed.

