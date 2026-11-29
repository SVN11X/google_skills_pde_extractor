# 02. Service Orchestration and Choreography on Google Cloud

- Path: `82` | Module ID: `course_templates_465`
- Submodules: 25 | Total chunks: 86

## Tabla de contenidos

- 00. Service Orchestration and Choreography on Google Cloud (`overview`, 1 chunks)
- 01. Course introduction (`video`, 2 chunks)
- 02. Module overview (`video`, 2 chunks)
- 03. What are microservices? (`video`, 4 chunks)
- 04. Benefits of microservices architectures (`video`, 3 chunks)
- 05. Challenges of microservices architectures (`video`, 3 chunks)
- 06. Quiz: Introduction to Microservices (`quiz`, 1 chunks)
- 07. Module summary (`video`, 2 chunks)
- 08. Module overview (`video`, 2 chunks)
- 09. Event-driven architecture (`video`, 2 chunks)
- 10. Benefits of event-driven applications (`video`, 3 chunks)
- 11. Quiz: Event-Driven Applications (`quiz`, 1 chunks)
- 12. Module summary (`video`, 2 chunks)
- 13. Module overview (`video`, 2 chunks)
- 14. Coordinating microservices (`video`, 3 chunks)
- 15. Choreography in Google Cloud (`video`, 4 chunks)
- 16. Orchestration in Google Cloud (`video`, 3 chunks)
- 17. Should I use choreography or orchestration? (`video`, 3 chunks)
- 18. Cloud Tasks (`video`, 3 chunks)
- 19. Cloud Scheduler (`video`, 3 chunks)
- 20. Lab intro: Building Event-Driven Orchestration on Google Cloud (`video`, 2 chunks)
- 21. Building Event-Driven Orchestration on Google Cloud (`lab`, 30 chunks)
- 22. Quiz: Choreography and Orchestration (`quiz`, 1 chunks)
- 23. Module summary (`video`, 2 chunks)
- 24. Course Resources (`document`, 2 chunks)

## 00. Service Orchestration and Choreography on Google Cloud (`overview`)
Sources: https://partner.skills.google/paths/82/course_templates/465

### [page] Service Orchestration and Choreography on Google Cloud
Source: https://partner.skills.google/paths/82/course_templates/465
ID: `4468a10055ff484c` | Provenance: `extracted_page`

# Service Orchestration and Choreography on Google Cloud

Origen: https://partner.skills.google/paths/82/course_templates/465

Course

# Service Orchestration and Choreography on Google Cloud

4 hours

Introductory

Updated about 2 months ago

Start

69

This course introduces you to event-based applications and teaches you how to use service orchestration and choreography to coordinate microservices. Using lectures and hands-on labs, you learn how to use Workflows, Eventarc, Cloud Tasks, and Cloud Scheduler to build microservices applications on Google Cloud.

Earn a badge today!

## 01. Course introduction (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652654, https://www.youtube.com/watch?v=504saFlnklM

### [page] Introduction - Course introduction | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652654
ID: `13a40c928d97e7e4` | Provenance: `extracted_page`

# Introduction - Course introduction | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652654

Previous

Mark as completed
Next

### [video_transcript] Video 504saFlnklM
Source: https://www.youtube.com/watch?v=504saFlnklM
Time: 0.78-99.91s | https://www.youtube.com/watch?v=504saFlnklM&t=0s
ID: `9d3e3cb28e3a821e` | Provenance: `whisper_hq`

Managing the communication between microservices in your application can be a challenging task, especially as your application scales in size and complexity. An event-based architecture and Google Cloud Managed Services for application integration can help you address the complexity. In the Service Orchestration and Choreography on Google Cloud course, learn how the orchestration and choreography patterns can be used to coordinate service communication, and how four managed services provided by Google Cloud can streamline the process. Hi, my name is Mike, and I'm a Technical Curriculum Developer here at Google Cloud. This course introduces you to the orchestration and choreography patterns and the services in Google Cloud used to coordinate microservices, workflows, event arc, cloud tasks, and cloud scheduler. This content is for application developers, architects, and cloud engineers who want to build applications with microservices through a series of video lectures quizzes and hands-on labs you get an introduction to microservices event-driven applications and the use of service choreography and orchestration in google cloud you learn how to describe the benefits and challenges of microservices based architectures and the advantages of event-driven applications in addition you learn to identify the strengths of orchestration and choreography and use workflows Event Arc, Cloud Tasks, and Cloud Scheduler to coordinate a microservices application on Google Cloud. Let's get started.

## 02. Module overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652655, https://www.youtube.com/watch?v=Ukdc-6BkE6o

### [page] Introduction to Microservices - Module overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652655
ID: `b207947646adff4b` | Provenance: `extracted_page`

# Introduction to Microservices - Module overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652655

Previous

Mark as completed
Next

### [video_transcript] Video Ukdc-6BkE6o
Source: https://www.youtube.com/watch?v=Ukdc-6BkE6o
Time: 0.77-26.29s | https://www.youtube.com/watch?v=Ukdc-6BkE6o&t=0s
ID: `57e00b263d468999` | Provenance: `whisper_hq`

Welcome to Module 1 of Service Orchestration and Choreography on Google Cloud, Introduction to Microservices. In this module, you learn about microservices, an architectural style for developing applications. We discuss the benefits you gain by developing your applications using microservices. We also discuss some challenges that a microservices architecture can introduce.

## 03. What are microservices? (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652656, https://www.youtube.com/watch?v=GvA597Fdlws

### [page] Introduction to Microservices - What are microservices? | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652656
ID: `6edc0af3d9589cf0` | Provenance: `extracted_page`

# Introduction to Microservices - What are microservices? | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652656

Previous

Mark as completed
Next

### [video_transcript] Video GvA597Fdlws
Source: https://www.youtube.com/watch?v=GvA597Fdlws
Time: 0.0-128.46s | https://www.youtube.com/watch?v=GvA597Fdlws&t=0s
ID: `9edd580327b8efc5` | Provenance: `whisper_hq`

Today, many new enterprise applications are being designed using a microservices architecture. What are microservices? First, we should understand how applications were traditionally designed. Early enterprise applications were developed as large, self-contained applications. These applications included the user interface, business logic, and data access code, with data persisted in a large relational database. These applications were designed to handle many tasks, and the codebase was necessarily complex. Each major change to the application tended to make the codebase even more complex. And because the code was all in a single application, the application code was often tightly coupled. This interdependent code was hard to maintain, making it difficult to fix bugs without introducing new ones. We now call these monolithic applications, or monoliths. Service-oriented architecture, or SOA, was an attempt to solve the challenges of monolithic applications. SOA is an architectural style that focuses on building reusable software components called services. Each service in a service-oriented architecture should execute a discrete business function, and communication between the services was implemented using messaging over defined service interfaces. SOA was typically implemented at an enterprise level. Organizations would map business activities into services and mandate interoperability and discoverability standards for their services. SOA did provide tangible benefits, but it typically produced mixed results. One clear benefit was that services were smaller and more loosely coupled than in large monolithic applications. Smaller services often led to smaller development teams focused on a single service and a smaller problem domain, which could improve efficiency.

### [video_transcript] Video GvA597Fdlws
Source: https://www.youtube.com/watch?v=GvA597Fdlws
Time: 128.46-264.39s | https://www.youtube.com/watch?v=GvA597Fdlws&t=128s
ID: `c5aaeff4271fd605` | Provenance: `whisper_hq`

Service reuse was also a large focus of SOA. Applications were created by combining services. The messages between services were handled by a messaging middleware component called the Enterprise Service Bus, or ESB. By managing connectivity, security, and message routing and transformation, the ESB enabled applications to be integrated, even for applications outside the organization. organization. Applications would connect to the ESB, and the ESB would transform protocols, route messages between services, and transform data. Though SOA reduced complexity in the service code, the complexity was typically shifted to ESB integrations. ESB integrations became the bottleneck in successfully launching and updating applications. The ESB was typically managed by a central team, and ESB integration work could face significant delays because all application and service teams needed ESB work. Changing an integration for one application might destabilize other applications using the integration. Even updates to the ESB software itself could break existing integrations, so ESB updates required significant testing. Microservices are an alternative, decentralized approach to decomposing applications into services. Microservices are separate services limited in scope. In this example, each of the business domains is in its own microservice with its own database. A microservice specifies an interface, typically an API, that is used by other services when calling the operations of the microservice. The separation of microservices tends to lead to loose coupling between the microservices. Loosely coupled services are easier to maintain, update, and deploy. When you're starting to design a new application, you may decide to start with microservices instead of a monolith.

### [video_transcript] Video GvA597Fdlws
Source: https://www.youtube.com/watch?v=GvA597Fdlws
Time: 264.39-342.31s | https://www.youtube.com/watch?v=GvA597Fdlws&t=264s
ID: `1cb757e2e4b60f39` | Provenance: `whisper_hq`

One of the most difficult parts of architecting a new microservices application is designing the service boundaries. If you're designing an application and you do not have expertise in the problem domain, choosing the separate services to create might be difficult. If you start with a monolithic application, you can build your application before you fully understand how to separate the services. You can migrate to a microservices architecture later as you gain more experience with the problem domain. It's easier to deliver microservices in an agile fashion than it is to deliver monoliths. If you require the ability to quickly release changes to your services, it probably makes sense to start with microservices. If you plan to grow the size of your team, microservices allow new team members to focus on smaller parts of the overall application. Team members aren't required to learn a large monolithic codebase. A microservices application provides natural service boundaries that allow for smaller teams with each team having reduced scope. When starting with a monolith, design your application to be modular so it's easier to to migrate to microservices in the future.

## 04. Benefits of microservices architectures (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652657, https://www.youtube.com/watch?v=ZNSJPWGqLY4

### [page] Introduction to Microservices - Benefits of microservices architectures | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652657
ID: `ca15de0bd8bb3659` | Provenance: `extracted_page`

# Introduction to Microservices - Benefits of microservices architectures | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652657

Previous

Mark as completed
Next

### [video_transcript] Video ZNSJPWGqLY4
Source: https://www.youtube.com/watch?v=ZNSJPWGqLY4
Time: 0.43-117.77s | https://www.youtube.com/watch?v=ZNSJPWGqLY4&t=0s
ID: `7c4010fec3757582` | Provenance: `whisper_hq`

Developing your applications as microservices has many benefits. One obvious benefit of microservices is that each microservice is simpler than the large, monolithic application. Each microservice has a smaller and simpler codebase, which generally allows for a single, small team to focus on the internal details of that microservice. It's easier for the members of that team to understand the microservice and update it without causing issues in other parts of the application. Microservices are typically easier to unit test because there are clear boundaries between different services. Microservices are also separately deployable, which allows teams to update their microservices on their own schedules. Other microservices are only affected when a breaking change is made to the interface of a microservice. These traits of microservices lead to more agile development, because microservices can be separately updated and deployed without affecting other services. Another benefit is that microservices can use different programming languages and technologies. Microservices connect using an API interface. The programming languages, frameworks, and technologies used by the microservice code do not affect calling services. A team can choose the languages and technologies that best suit their service. Microservices running on one platform can also connect to microservices running on a different platform. Microservices, which typically connect using HTTP APIs, can call each other without worrying about where the service is located. A third benefit of microservices is the ability to separately scale microservices. Each microservice can be scaled separately, dedicating more resources only to those services that require more capacity.

### [video_transcript] Video ZNSJPWGqLY4
Source: https://www.youtube.com/watch?v=ZNSJPWGqLY4
Time: 117.77-134.77s | https://www.youtube.com/watch?v=ZNSJPWGqLY4&t=117s
ID: `6391daec360ad7dc` | Provenance: `whisper_hq`

Microservices are typically easy to scale up and down based on fluctuations in traffic. Instead of building the infrastructure required when the load is highest, the infrastructure, and therefore cost, can be optimized based on the current traffic requirements.

## 05. Challenges of microservices architectures (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652658, https://www.youtube.com/watch?v=hYDwVrxCvec

### [page] Introduction to Microservices - Challenges of microservices architectures | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652658
ID: `c6498964c68f246e` | Provenance: `extracted_page`

# Introduction to Microservices - Challenges of microservices architectures | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652658

Previous

Mark as completed
Next

### [video_transcript] Video hYDwVrxCvec
Source: https://www.youtube.com/watch?v=hYDwVrxCvec
Time: 0.0-118.02s | https://www.youtube.com/watch?v=hYDwVrxCvec&t=0s
ID: `9c071bffda1e9317` | Provenance: `whisper_hq`

The microservices architecture is a common architecture for new enterprise applications being developed today. However, microservices architectures also provide significant challenges. In a microservices architecture, each microservice tends to be simpler and easier to understand than the monolithic application. Each service can be developed, deployed, and tested separately. However, having more deployable entities creates a greater operational burden for an organization. The operations team must manage tens, hundreds, or thousands of microservices. Automated builds, testing, and deployments are crucial to maintaining the health and efficiency of your applications and your operational team. With so many services, it's also important to maintain consistent logging, reporting, security, and authorization for your services. A microservices architecture includes the communication between microservices, which can be complex. If you do not design your systems well, it can be difficult to understand the spider web of communication between microservices. Microservices can also introduce communication latency. For a monolith, calls between components are typically in the same process, running on the same hardware. With microservices, calls between services happen across the network, which can be thousands of times slower. When a business operation requires many microservice calls, the latency can be significant. While unit testing for each microservice can be straightforward, Integration testing is typically more challenging. The distributed nature of microservices often means that testing the entire system requires modeling the entire production deployment. Debugging a microservices architecture can also be difficult.

### [video_transcript] Video hYDwVrxCvec
Source: https://www.youtube.com/watch?v=hYDwVrxCvec
Time: 118.02-145.56s | https://www.youtube.com/watch?v=hYDwVrxCvec&t=118s
ID: `65d03912690a25a7` | Provenance: `whisper_hq`

If an application consists of many microservices, and each microservice creates its own logs, tracing calls that span many microservices can be challenging. Microsofting microservices requires a commitment to automation and operational excellence. The benefits of microservices generally outweigh the challenges, and we will see how service orchestration and choreography can reduce the complexity of microservice-based applications.

## 06. Quiz: Introduction to Microservices (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/465/quizzes/652659

### [page] Introduction to Microservices - Quiz: Introduction to Microservices | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/quizzes/652659
ID: `4395ae6838c6a6f9` | Provenance: `extracted_page`

# Introduction to Microservices - Quiz: Introduction to Microservices | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/quizzes/652659

### Quiz: Introduction to Microservices

Previous

Next

## 07. Module summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652660, https://www.youtube.com/watch?v=ikTWV8QzYHY

### [page] Introduction to Microservices - Module summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652660
ID: `d3bdedbb91beb404` | Provenance: `extracted_page`

# Introduction to Microservices - Module summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652660

Previous

Mark as completed
Next

### [video_transcript] Video ikTWV8QzYHY
Source: https://www.youtube.com/watch?v=ikTWV8QzYHY
Time: 0.34-22.34s | https://www.youtube.com/watch?v=ikTWV8QzYHY&t=0s
ID: `b9950703c057f566` | Provenance: `whisper_hq`

This is the end of the first module of the course, Service Orchestration and Choreography in Google Cloud. In this module, Introduction to Microservices, you learned about microservices which were compared to monolithic and SOA applications. You also learned about the benefits and challenges of using a microservices architecture.

## 08. Module overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652661, https://www.youtube.com/watch?v=Hu74QTMAJEY

### [page] Event-Driven Applications - Module overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652661
ID: `4eb832a44f800698` | Provenance: `extracted_page`

# Event-Driven Applications - Module overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652661

Previous

Mark as completed
Next

### [video_transcript] Video Hu74QTMAJEY
Source: https://www.youtube.com/watch?v=Hu74QTMAJEY
Time: 0.0-20.18s | https://www.youtube.com/watch?v=Hu74QTMAJEY&t=0s
ID: `63dc5142bf26cc80` | Provenance: `whisper_hq`

Welcome to Module 2 of Service Orchestration and Choreography on Google Cloud, Event-Driven Applications. In this module, you learn about event-driven architecture, a useful pattern for communication when using microservices. You also learn about the benefits of using event-driven architecture for your applications.

## 09. Event-driven architecture (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652662, https://www.youtube.com/watch?v=D5i8Oct0umA

### [page] Event-Driven Applications - Event-driven architecture | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652662
ID: `bea66b9c81b5f611` | Provenance: `extracted_page`

# Event-Driven Applications - Event-driven architecture | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652662

Previous

Mark as completed
Next

### [video_transcript] Video D5i8Oct0umA
Source: https://www.youtube.com/watch?v=D5i8Oct0umA
Time: 0.11-115.91s | https://www.youtube.com/watch?v=D5i8Oct0umA&t=0s
ID: `ccab72b3a8cb9c3f` | Provenance: `whisper_hq`

Many applications built using microservices will benefit from an event-driven architecture. Before we discuss event-driven architecture, we must understand events. An event is a record of something that has happened. Examples of events are an employee logging into an application, or a product being added to a shopping cart. That definition may seem obvious. However, when we are discussing event-driven architectures, there are other important attributes of events. First, an event is typically treated as an immutable fact. It's an historical record of an occurrence, and it should not be modified or deleted. Second, an event can be generated even if it's never consumed. Many applications that produce events don't know whether the events they generate are ever consumed. Third, an event can be persisted indefinitely and can be consumed as many times as necessary. A single event can be consumed by many services, allowing event processing to occur in parallel. As discussed earlier, the spider web of point-to-point communication between microservices can be a challenge. Each service must know how to communicate with all downstream services. communication tends to introduce coupling between the microservices. An event-driven architecture inserts an event intermediary between the services. When a service acts as an event producer, it sends events to the intermediary. It isn't necessary for the service to know anything about the services that are consuming the events. A service can also act as an event consumer, receiving events from the intermediary. Event consumers understand how to handle an event. The consumers do not have to know any details about the event producer.

## 10. Benefits of event-driven applications (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652663, https://www.youtube.com/watch?v=cuhwzy-DFD0

### [page] Event-Driven Applications - Benefits of event-driven applications | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652663
ID: `013acbbc4d1f4d52` | Provenance: `extracted_page`

# Event-Driven Applications - Benefits of event-driven applications | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652663

Previous

Mark as completed
Next

### [video_transcript] Video cuhwzy-DFD0
Source: https://www.youtube.com/watch?v=cuhwzy-DFD0
Time: 0.14-121.02s | https://www.youtube.com/watch?v=cuhwzy-DFD0&t=0s
ID: `836e385530370227` | Provenance: `whisper_hq`

There are several benefits of event-driven applications. A centralized event service can simplify the auditing and control for a distributed application. A log of immutable events can be used for auditing purposes. Events can provide a timed, ordered record of every change to the state of an application. A centralized event service can also help you control access to particular services and data. By requiring authentication and authorization at the event service, you can limit access to each of your event-based services. When using an event intermediary, the producer and consumer of an event are decoupled. Services can create an event without having to send direct requests to any services that consume the event. Services can also consume an event without knowing anything about the service that generated the event. This decoupling means that there's no point-to-point spiderweb of communication. Each event travels through the event intermediary, which routes the event to the correct consumer or consumers. A producer or consumer is only required to know the format of a specific event. An extra benefit of this decoupling is that new event consumers can be added to your application without modifying any existing services. Microservices applications are sometimes designed to use synchronous request-response calls. The health of a service is affected by the health of the services that it calls, directly or indirectly. When a single service fails, it can bring down your entire application. With an event based architecture, events are generated asynchronously and events are created without waiting for a response. An architecture can be designed to survive the temporary loss of a service. Events sent to the unhealthy service

### [video_transcript] Video cuhwzy-DFD0
Source: https://www.youtube.com/watch?v=cuhwzy-DFD0
Time: 121.02-160.84s | https://www.youtube.com/watch?v=cuhwzy-DFD0&t=121s
ID: `5b2c5f9eecc2d472` | Provenance: `whisper_hq`

can be replayed or re-delivered when the service comes back up. This asynchronous handling of events leads to more resilient applications. When services are asynchronous, push-based messaging allows clients to receive updates without needing to continuously pull remote services. When using a polling model, consumers must continuously pull to determine when there's work to be done. Pulling typically leads to increased network I.O. and unnecessary delays in processing. A push-based model allows consumers to automatically be notified when there are events to be consumed. Events are efficiently routed to consumers.

## 11. Quiz: Event-Driven Applications (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/465/quizzes/652664

### [page] Event-Driven Applications - Quiz: Event-Driven Applications | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/quizzes/652664
ID: `12179daba97c892c` | Provenance: `extracted_page`

# Event-Driven Applications - Quiz: Event-Driven Applications | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/quizzes/652664

### Quiz: Event-Driven Applications

Previous

Next

## 12. Module summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652665, https://www.youtube.com/watch?v=Rtnc71kfo0k

### [page] Event-Driven Applications - Module summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652665
ID: `4ef24e0eca65f743` | Provenance: `extracted_page`

# Event-Driven Applications - Module summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652665

Previous

Mark as completed
Next

### [video_transcript] Video Rtnc71kfo0k
Source: https://www.youtube.com/watch?v=Rtnc71kfo0k
Time: 0.27-17.27s | https://www.youtube.com/watch?v=Rtnc71kfo0k&t=0s
ID: `5c1af42bf4831af3` | Provenance: `whisper_hq`

This is the end of the second module of the course, Service Orchestration and Choreography in Google Cloud. In this module, Event-Driven Applications, you learned about event-driven architecture. You also learned about the benefits of building event-driven applications.

## 13. Module overview (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652666, https://www.youtube.com/watch?v=-IRrZnZH9_E

### [page] Choreography and Orchestration - Module overview | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652666
ID: `d7832d6defb112af` | Provenance: `extracted_page`

# Choreography and Orchestration - Module overview | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652666

Previous

Mark as completed
Next

### [video_transcript] Video -IRrZnZH9_E
Source: https://www.youtube.com/watch?v=-IRrZnZH9_E
Time: 0.7-65.26s | https://www.youtube.com/watch?v=-IRrZnZH9_E&t=0s
ID: `00ccc52809ae7a75` | Provenance: `whisper_hq`

Welcome to Module 3 of Service Orchestration and Choreography on Google Cloud, Choreography and Orchestration. In this module, you learn about two primary patterns for coordinating microservices, choreography and orchestration. We explore the choreography pattern. You learn how PubSub and EventArc can help you choreograph communication between microservices. We also discuss when you should use EventArc for your applications. You also learn about Workflows, Google Cloud's orchestration service. We discuss when Workflows is the correct coordination solution. We compare the use cases for choreography and orchestration, and you learn how each pattern can be used in your applications. You learn about Cloud Tasks, a service that helps you manage asynchronous HTTP requests. You learn about Cloud Scheduler, a service for managing scheduled jobs. Finally, this module concludes with a lab where you use all of these Google Cloud services to create a machine learning driven image application.

## 14. Coordinating microservices (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652667, https://www.youtube.com/watch?v=9cKxqYwL-fI

### [page] Choreography and Orchestration - Coordinating microservices | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652667
ID: `974150427d716592` | Provenance: `extracted_page`

# Choreography and Orchestration - Coordinating microservices | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652667

Previous

Mark as completed
Next

### [video_transcript] Video 9cKxqYwL-fI
Source: https://www.youtube.com/watch?v=9cKxqYwL-fI
Time: 0.18-111.5s | https://www.youtube.com/watch?v=9cKxqYwL-fI&t=0s
ID: `d8c3d87928f63fd9` | Provenance: `whisper_hq`

One challenging aspect of using a microservices architecture is coordinating the communication between microservices. When you use a microservices architecture, you benefit from scalability, reusability, and ease of change. Each microservice is smaller and simpler to design than a monolithic application, but some complexity is shifted from the service to inter-service communications. Multiple microservices are often combined to form business processes. The coordination of the communication becomes a key aspect of the design of your application. There are two basic approaches to coordination in an event-driven architecture – service choreography and service orchestration. Service choreography has similarities to the choreography of a dance performance. When a dance is choreographed, the dancers are instructed how to perform the dance, but dancers are fully responsible for performing their parts during the performance. With service choreography, each service works independently. Each service is responsible for receiving and sending events asynchronously, typically following defined rules of interaction between services. The event structures that are exchanged between services are specified, and each service must generate and expect services in the correct formats. With choreography, services are loosely coupled, and can be created, changed, and scaled separately. One choreography challenge is that the business logic is distributed. A distributed application can be harder to understand because there is no central source of truth. Service orchestration is similar to an orchestra performance. Each musician in the orchestra knows how to play their instrument, but the conductor takes an active role during the performance to ensure that the musicians are synchronized.

### [video_transcript] Video 9cKxqYwL-fI
Source: https://www.youtube.com/watch?v=9cKxqYwL-fI
Time: 111.5-156.02s | https://www.youtube.com/watch?v=9cKxqYwL-fI&t=111s
ID: `c6402a82c2d7a587` | Provenance: `whisper_hq`

With service orchestration, each service performs its own tasks, but the central orchestrator controls all interactions between the services. Services do not need to know about or communicate with other services in the orchestration. As with service choreography, the services are loosely coupled, and can be created, changed, and scaled separately. Another benefit of orchestration is that it provides a high-level view of business processes which helps with understanding the application, tracking execution, and troubleshooting issues. Unlike the fully distributed services in the service choreography pattern, service orchestration has a single point of failure. If the orchestrator is not operable, the orchestrated processes cannot run.

## 15. Choreography in Google Cloud (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652668, https://www.youtube.com/watch?v=YwHUxFJTaoI

### [page] Choreography and Orchestration - Choreography in Google Cloud | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652668
ID: `e89b2247318feee6` | Provenance: `extracted_page`

# Choreography and Orchestration - Choreography in Google Cloud | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652668

Previous

Mark as completed
Next

### [video_transcript] Video YwHUxFJTaoI
Source: https://www.youtube.com/watch?v=YwHUxFJTaoI
Time: 0.08-114.08s | https://www.youtube.com/watch?v=YwHUxFJTaoI&t=0s
ID: `3fa9bb3523621ab6` | Provenance: `whisper_hq`

now that you understand the basics of service choreography and orchestration we will discuss how you can choreograph services in google cloud pubsub is one of the services on google cloud that can be used to choreograph services pubsub is a fully managed real-time messaging service that lets you send and receive messages between independent services or applications a publisher sends a message to a pubsub topic this publisher is often a custom built application but it could also be a google service the message is stored within pubsub and then delivered to the message queue for each subscriber for the topic each pubsub subscriber then receives the message a subscriber with a pull subscription would occasionally pull for messages that have been sent to the topic a push subscription would cause the message to be automatically sent to a configured endpoint for the subscription the subscriber would then acknowledge the message. Acknowledging a message removes it from the queue. The deletion of the queued message follows handling of the message, which guarantees that a message will be handled at least once. Here is an example of using PubSub to connect services and build an application. This diagram shows an image resizing application. A PubSub topic is created for image uploads. A specific cloud storage bucket is configured to send a PubSub message to that topic when a new image is received. When the mobile device application uploads a new image to the image uploads bucket, a PubSub message is automatically sent to PubSub. This message is then forwarded to the two subscribers, the resizing service and the upload confirm application. The upload confirm application updates Firestore, storing the fact that the image upload completed successfully.

### [video_transcript] Video YwHUxFJTaoI
Source: https://www.youtube.com/watch?v=YwHUxFJTaoI
Time: 114.08-231.44s | https://www.youtube.com/watch?v=YwHUxFJTaoI&t=114s
ID: `69dc4d3c15f83882` | Provenance: `whisper_hq`

The resizing service resizes the image, storing it in the resized image bucket, and also updating Firestore with the status. The application can track status updates in Firestore using Firebase real-time database updates. Each of the Cloud Run services can remain fairly simple, with PubSub initiating processing when there's an image to act upon. Event Arc is Google Cloud's fully managed eventing system that makes building event-driven applications easy. EventArc supports many Google Cloud products as event sources. For some Google Cloud services, the source can directly send events to EventArc. For Google services or event types that do not support direct access, EventArc can seamlessly use Cloud Audit Logs entries to generate events. Third-party providers can also utilize the EventArc API to create events. don't need to write code to parse audit logs or poll for events. PubSub messages to specified topics may also be used as event sources. This integration allows custom applications to send events. An event trigger is a rule-based filter to route specific event types from a particular event source to specified event consumers or targets. EventArc uses PubSub as its transport layer due to its superior reliability and observability. EventArc automatically creates and manages PubSub topics and subscriptions to facilitate event delivery. Your applications only need to accept HTTP requests that are automatically sent by EventArc. Applications do not need to use PubSub directly. Events are delivered to targets using the standard CNCF cloud events format, regardless of event source. Whenever you create a trigger, you can see the format and fields that will be used for that specific event.

### [video_transcript] Video YwHUxFJTaoI
Source: https://www.youtube.com/watch?v=YwHUxFJTaoI
Time: 231.44-324.12s | https://www.youtube.com/watch?v=YwHUxFJTaoI&t=231s
ID: `f2941812ea3366a6` | Provenance: `whisper_hq`

The Cloud Events format used by Event Arc specifies a common metadata format for describing event data, providing interoperability across services, platforms, and systems. Publishers of events historically tended to use their own formats for their events. By standardizing on a specific format, Cloud Events allows developers to use the same event handling logic in their code, regardless of the source or type of the event. Cloud Events provides SDKs for many of the common programming languages in use today, like Python, JavaScript, Java, Go, C Sharp, Ruby, and PHP. Developers can use these SDKs to easily parse incoming events, increasing code portability and developer productivity. EventArc is an abstraction layer on top of PubSub that provides some significant benefits when designing an event-driven application. EventArc can use many built-in services as a source for events. EventArc makes it easy to detect changes within many Google Cloud services and third-party applications and automatically trigger code to run in response to those changes. EventArc provides a simple rule-based interface to select the source, filter, and destination of a trigger. With PubSub, you must write code to ingest events and manage topics and subscriptions. Finally, you should use EventArc when you want a standardized event format. By using the standard Cloud Events format, you can use Cloud Event SDKs to create and consume events.

## 16. Orchestration in Google Cloud (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652669, https://www.youtube.com/watch?v=EKgqZ2nV1Kc

### [page] Choreography and Orchestration - Orchestration in Google Cloud | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652669
ID: `ae6a28c6f1697850` | Provenance: `extracted_page`

# Choreography and Orchestration - Orchestration in Google Cloud | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652669

Previous

Mark as completed
Next

### [video_transcript] Video EKgqZ2nV1Kc
Source: https://www.youtube.com/watch?v=EKgqZ2nV1Kc
Time: 0.08-110.46s | https://www.youtube.com/watch?v=EKgqZ2nV1Kc&t=0s
ID: `57f8ed20f8d63f0a` | Provenance: `whisper_hq`

Google Cloud's Workflows platform can be used to implement the service orchestration pattern. Workflows is a fully managed orchestration platform which acts as the central orchestrator for the service orchestration pattern. You design and deploy workflows which orchestrate Google Cloud services and API calls to build stateful, automated processes. A workflow provides a central source of truth for the application flow. Each execution of a workflow is logged and is observable, which makes it easier to understand the current state of the workflow and troubleshoot any issues. A workflow can hold state, retry, pull, or wait for up to a year. This flexibility allows for creation of long-running business processes. Here's an example product ordering workflow. The first step in the workflow process is to check the Firestore inventory database for availability of the ordered products. If the items are available, they are locked. The workflow follows one of two paths, depending on whether any of the items are out of stock. The out-of-stock Boolean condition is available throughout the workflow, and is also used at the end of the process. If every item in the order is available, the workflow calls a Cloud Run function to prepare the order confirmation message. If one or more items is out of stock, a Cloud Run service is triggered to request more inventory from the relevant suppliers. After the Cloud Run service is called, a we're sorry message is prepared for the customer. Next, the inventory and order details are updated in the Firestore databases. The customer is then sent an email indicating whether the order was successful or not. Finally, if one or more items is out of stock, a Slack message is posted to notify the sales rep.

### [video_transcript] Video EKgqZ2nV1Kc
Source: https://www.youtube.com/watch?v=EKgqZ2nV1Kc
Time: 111.84-150.38s | https://www.youtube.com/watch?v=EKgqZ2nV1Kc&t=111s
ID: `48194c5c60a62632` | Provenance: `whisper_hq`

Each workflow execution, which handles a single transaction, is logged for troubleshooting or tracing. The workflow handles retries or exceptions thrown by APIs, improving the reliability of the entire process. Workflows is an excellent choice when you want to chain HTTP-based microservices into durable and stateful workflows. Workflows lets you implement long running processes and maintain observability for each execution. Workflows is also a great choice for performing operations on a set of items or batch data. Robust error handling can guarantee that each item is processed correctly.

## 17. Should I use choreography or orchestration? (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652670, https://www.youtube.com/watch?v=xX-zP8FxDqg

### [page] Choreography and Orchestration - Should I use choreography or orchestration? | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652670
ID: `ef3f59a81fdf2469` | Provenance: `extracted_page`

# Choreography and Orchestration - Should I use choreography or orchestration? | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652670

Previous

Mark as completed
Next

### [video_transcript] Video xX-zP8FxDqg
Source: https://www.youtube.com/watch?v=xX-zP8FxDqg
Time: 0.05-105.77s | https://www.youtube.com/watch?v=xX-zP8FxDqg&t=0s
ID: `de6a3b63b34e5769` | Provenance: `whisper_hq`

Now that you've learned how choreography and orchestration work in Google Cloud, which pattern is better, choreography or orchestration? Like many application architecture decisions, the answer is it depends. The better question is, when should I use choreography, and when should I use orchestration? When you use event-based choreography, you rely on the receiving service to control the communication. When Service A completes some work and sends an event, Service A has no idea whether any other service will act on that event. It is not the responsibility of Service A to know whether any downstream service or services are consuming the event. Using EventArc, most Google Cloud or custom services can act as an event producer. A receiver of an event, though, must understand the details of the event to be consumed. In the example shown here, Service B consumes the event that was sent by Service A. Service B understands the formatting of the event and how to act on the event. Service B might also know that the event was sent by Service A, but it is not directly coupled to Service A. It is possible to implement the product ordering flow using choreography. Each service would send an event to indicate readiness for the next step in the process. The out-of-stock decision points could be implemented by specific services, deciding whether to send the in-stock or out-of-stock events. stock events. However, an enterprise order system requires visibility, error handling, and retries. Implementing these features in an event-based solution can be difficult. How would you troubleshoot issues with an event-based system? What happens if the process somehow aborts between locking the inventory in the database and updating the inventory in order? How do you make sure that requests

### [video_transcript] Video xX-zP8FxDqg
Source: https://www.youtube.com/watch?v=xX-zP8FxDqg
Time: 105.77-194.83s | https://www.youtube.com/watch?v=xX-zP8FxDqg&t=105s
ID: `2d109f95f1510db5` | Provenance: `whisper_hq`

are successfully sent to suppliers? With orchestration, each workflow execution is tracked separately the ordering process logic which may be built using many services or functions is defined in a single location retries and error handling can provide a reliable order handling flow sometimes your architecture requires decentralized control which cannot be provided by a single orchestrated workflow with orchestration if these services are built and managed by different teams or organizations shared management of the central orchestration process can be difficult. Choreography provides decentralized control, where each of the services or applications connects to the others using events. Each service can be separately managed by a different team or organization. Orchestration is a strong pattern when you want to control a complex process that you can manage centrally. Choreography is more appropriate when combining separate, decentralized services and applications using events, or when you want to leverage events from Google Cloud Services. You may find that using workflows and orchestration provides a visibility, air handling, and reliability required to create your complex services. You can use Event Arc to send events between the services. In the example shown here, the order, fulfillment, and marketing services are implemented using workflows. Event triggers between the services and the detection of new order files being uploaded into a cloud storage bucket are implemented using Event Arc.

## 18. Cloud Tasks (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652671, https://www.youtube.com/watch?v=U7RRh9Lo2K0

### [page] Choreography and Orchestration - Cloud Tasks | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652671
ID: `aa7b37f6ec8193e6` | Provenance: `extracted_page`

# Choreography and Orchestration - Cloud Tasks | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652671

Previous

Mark as completed
Next

### [video_transcript] Video U7RRh9Lo2K0
Source: https://www.youtube.com/watch?v=U7RRh9Lo2K0
Time: 0.27-112.69s | https://www.youtube.com/watch?v=U7RRh9Lo2K0&t=0s
ID: `4091d403dd5c4c31` | Provenance: `whisper_hq`

Cloud Tasks lets you manage the execution, dispatch, and delivery of large numbers of distributed tasks. A task is a piece of work that can be processed independently by dispatching it to an HTTP service. You can set up a queue for tasks that will be sent to a particular service. A task added to this queue will be automatically dispatched to your chosen HTTP service. The return status code indicates whether the task has been completed successfully or should be retried. When sending a task to a queue, you can schedule the task to be dispatched at a specified future time. You can configure the queue with a maximum rate to dispatch tasks or a maximum number of tasks that can be dispatched concurrently. You can also specify the maximum number of attempts and the delay between attempts when tasks are retried. At least once delivery is supported, with best effort task deduplication when task names are explicitly provided. HTTP services that require authentication may be called by automatically attaching a token associated with a service account of the application creating the task. Although Cloud Tasks and PubSub are conceptually similar, both implementing message passing and asynchronous integration, they are designed for different use cases. With Cloud Tasks, the task creator uses explicit invocation, where the creator retains full control over the execution and destination of the task. The creator places the task in a queue attached to a specified endpoint, and the creator can defer the dispatching of the task. With PubSub, the message publisher uses implicit invocation. The publisher implicitly causes any subscribers to execute by publishing the message, but the publisher has no control over which subscribing services receive the message.

### [video_transcript] Video U7RRh9Lo2K0
Source: https://www.youtube.com/watch?v=U7RRh9Lo2K0
Time: 112.69-156.59s | https://www.youtube.com/watch?v=U7RRh9Lo2K0&t=112s
ID: `6d056b0ec19710f2` | Provenance: `whisper_hq`

CloudTask is appropriate for use cases where an application wants to asynchronously execute a specific service, and possibly control the timing of the execution. PubSub should be used for event-based architectures that rely on receiving services reacting to events generated by other services. CloudTask does a great job of separating out independent pieces of work to be processed asynchronously. Slow background operations can be offloaded to a separate worker, reducing the work required by the main application and improving response time. Unlike PubSub, the application retains control of the execution, specifying the endpoint to handle the offloaded task. Cloud Tasks lets you configure retries, scheduling, and rate limiting.

## 19. Cloud Scheduler (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652672, https://www.youtube.com/watch?v=V3ioGnghsww

### [page] Choreography and Orchestration - Cloud Scheduler | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652672
ID: `ce73a8cd8ffd45b1` | Provenance: `extracted_page`

# Choreography and Orchestration - Cloud Scheduler | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652672

Previous

Mark as completed
Next

### [video_transcript] Video V3ioGnghsww
Source: https://www.youtube.com/watch?v=V3ioGnghsww
Time: 0.24-116.94s | https://www.youtube.com/watch?v=V3ioGnghsww&t=0s
ID: `5800b87400e8fbf2` | Provenance: `whisper_hq`

Another managed service that can be used in your orchestration and choreography designs is Cloud Scheduler. Cloud Scheduler is a fully managed, enterprise-grade cron job scheduler which can be managed from a single dashboard. Cloud Scheduler is used to schedule jobs that should be executed on a defined schedule or at regular intervals. Jobs are specified using the familiar Unix cron job format, allowing a job to be run multiple times a day or on specific days and months. Jobs can be sent to PubSub topics, App Engine applications, or publicly accessible HTTP endpoints. Like Cloud Tasks, Cloud Scheduler can attach tokens associated with a specified service account to HTTP requests. Jobs also have guaranteed execution, and failed job executions can be retried. The Unix cron string format is a set of five space-separated fields on a single line that indicates when a job should be executed. The first field is the minute. A 15 in this field means that the job would execute 15 minutes past the hour. The second field is the hour. A zero in this field indicates that the job executes within the hour following midnight. The third and fourth fields are the day of the month and the month respectively. These fields limit execution to the specified days of the month and months. The last field is the day of the week, ranging between 0 for Sunday and 6 for Saturday. A field can contain a single number, a range of numbers, or a list of numbers and ranges. Ranges are two numbers separated by a hyphen, and the range is inclusive. An asterisk indicates the entire allowed range. Following a range with a slash and a number will skip that number of values throughout the range. An hour setting of asterisk slash two would indicate that the execution should occur every two hours.

### [video_transcript] Video V3ioGnghsww
Source: https://www.youtube.com/watch?v=V3ioGnghsww
Time: 116.94-191.44s | https://www.youtube.com/watch?v=V3ioGnghsww&t=116s
ID: `f5a7cb199d1afff7` | Provenance: `whisper_hq`

A list of numbers or ranges can be specified by separating the values with commas. Your job schedule can be specified for a specific time zone. The default time zone is UTC. Time zones with daylight savings time can cause jobs to be skipped when the clocks are set forward, or run twice when the clocks are set backward. Using the UTC time zone is recommended to avoid this issue. Cloud Scheduler is Google Cloud's solution for scheduling recurring jobs. Scheduled jobs are managed from a single dashboard. Jobs are created using the industry standard Unix cron format and can trigger PubSub messages and securely call Cloud Run functions, Cloud Run services, or HTTP endpoints. Many of the previous examples come from this sketchnote, Service Orchestration in Google Cloud. This sketchnote introduces the tools that make up the application integration toolbox. A full-featured application developed using a microservices architecture may benefit from any or all of these services. Now you understand when to use choreography and orchestration and how these application integration products can help you create compelling and maintainable applications.

## 20. Lab intro: Building Event-Driven Orchestration on Google Cloud (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652673, https://www.youtube.com/watch?v=DXjMtaAzX6k

### [page] Choreography and Orchestration - Lab intro: Building Event-Driven Orchestration on Google Cloud | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652673
ID: `484b70b7f9782e66` | Provenance: `extracted_page`

# Choreography and Orchestration - Lab intro: Building Event-Driven Orchestration on Google Cloud | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652673

Previous

Mark as completed
Next

### [video_transcript] Video DXjMtaAzX6k
Source: https://www.youtube.com/watch?v=DXjMtaAzX6k
Time: 0.28-80.16s | https://www.youtube.com/watch?v=DXjMtaAzX6k&t=0s
ID: `80806056d03f4b98` | Provenance: `whisper_hq`

Workflows, EventArc, Cloud Tasks, and Cloud Scheduler provide a powerful set of features that can be used to create exciting applications when using a microservices architecture. In this lab, you use these four services to implement a series of steps that occur when an image is added to a cloud storage bucket. You create an EventArc trigger that detects when an image file is uploaded to a cloud storage bucket. The trigger starts a workflow to analyze the image and create a thumbnail. Another EventArc trigger will run a delete image service in Cloud Run when an image file is deleted from the bucket. You create a workflow that receives the file creation event from EventArc. This workflow calls the Cloud Vision API to analyze the photo, and then the workflow extracts metadata from the Cloud Vision response. If the image content is safe, the image metadata is stored in Firestore, and a cloud task is queued to create an image thumbnail. The Cloud Task starts a Cloud Run service that creates a thumbnail of the uploaded image. Finally, Cloud Scheduler starts a Cloud Run service every minute to create a collage of the latest image thumbnails. This lab shows how easy it is to build compelling applications in Google Cloud using Event Arc, Workflows, Cloud Tasks, and Cloud Scheduler.

## 21. Building Event-Driven Orchestration on Google Cloud (`lab`)
Sources: https://partner.skills.google/paths/82/course_templates/465/labs/652674

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `dbd2b7ecee0fc37c` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/465/labs/652674

#### Checkpoints

Create cloud storage buckets

Check my progress

/ 10

Create the Firestore composite index

Check my progress

/ 10

Create the cloud tasks queue

Check my progress

/ 10

Deploy the Cloud Run services

Check my progress

/ 10

Create a function to parse the Cloud Vision response

Check my progress

/ 10

Create the workflow

Check my progress

/ 10

Create a trigger to start the workflow

Check my progress

/ 10

Test the add image workflow

Check my progress

/ 10

Add a scheduled job to create the collage

Check my progress

/ 10

Trigger a service to delete image files and metadata

Check my progress

/ 10

Create cloud storage buckets

Check my progress

/ 10

Create the Firestore composite index

Check my progress

/ 10

Create the cloud tasks queue

Check my progress

/ 10

Deploy the Cloud Run services

Check my progress

/ 10

Create a function to parse the Cloud Vision response

Check my progress

/ 10

Create the workflow

Check my progress

/ 10

Create a trigger to start the workflow

Check my progress

/ 10

Test the add image workflow

Check my progress

/ 10

Add a scheduled job to create the collage

Check my progress

/ 10

Trigger a service to delete image files and metadata

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `f52a41583cf01d34` | Provenance: `extracted_page`

[Serverless computing](https://cloud.google.com/serverless) on Google Cloud lets you develop and deploy highly scalable applications on a fully managed serverless platform. Services are automatically scaled up and down depending on traffic.

[Service integration](https://cloud.google.com/service-integration) lets you easily integrate your services in an asynchronous, loosely coupled manner, allowing rapid innovation. [Eventarc](https://cloud.google.com/eventarc) lets you build event-driven architectures without requiring infrastructure management. [Workflows](https://cloud.google.com/workflows) lets you easily build reliable applications by orchestrating services and APIs. [Cloud Scheduler](https://cloud.google.com/scheduler) is a fully managed cron job service for scheduling your workloads. [Cloud Tasks](https://cloud.google.com/tasks) is a fully managed service for creating distributed task queues. Eventarc, Workflows, Cloud Scheduler, and Cloud Tasks help you integrate your services while maintaining observability, reliability, and security.

In this lab, you use [Workflows](https://cloud.google.com/workflows) to create a workflow that manages the process of creating thumbnails and extracting metadata from incoming images. [Eventarc](https://cloud.google.com/eventarc) detects when an image is uploaded to a [Cloud Storage](https://cloud.google.com/storage) bucket and starts an execution of your workflow.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `411db81be177252d` | Provenance: `extracted_page`

The workflow calls the [Cloud Vision](https://cloud.google.com/vision) API to analyze the uploaded photo. Cloud Vision determines whether the image is safe, detects text in the image, and provides labels for the image content. The vision data is extracted using a custom function created in [Cloud Run functions](https://cloud.google.com/functions). The extracted data is saved in [Firestore](https://cloud.google.com/firestore), Google Cloud's fully managed serverless document database. The workflow also uses Cloud Tasks to queue a task for creating a thumbnail.

[Cloud Build](https://cloud.google.com/build) is used to build three services that are deployed in [Cloud Run](https://cloud.google.com/run), a serverless platform for running containerized services. One of these services creates a thumbnail in response to the task created by the workflow.

The second service creates a photo collage of the most recent images. The collage service runs on a schedule created in Cloud Scheduler.

The third service is triggered by Eventarc when an image is deleted from the Cloud Storage bucket. This service will remove the metadata and thumbnail image for the deleted image.

### What you will learn

In this lab, you will learn to:

- Asynchronously trigger services and workflows using Eventarc.
- Orchestrate services and APIs using Workflows.
- Manage a distributed task queue using Cloud Tasks.
- Execute services on a schedule using Cloud Scheduler.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2e544a3eb724acca` | Provenance: `extracted_page`

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `e2506ed958631f71` | Provenance: `extracted_page`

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

## Task 1. Enable APIs and create Cloud Storage buckets

In this task, you enable required APIs. You also create two buckets in Cloud Storage: one for uploading images, and one to store images generated by your application.

### Enable APIs

1. To enable the required APIs, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `e0cfeb88e90790c3` | Provenance: `extracted_page`

gcloud services enable \
   workflows.googleapis.com \
   workflowexecutions.googleapis.com \
   eventarc.googleapis.com \
   tasks.googleapis.com \
   cloudscheduler.googleapis.com \
   storage.googleapis.com \
   vision.googleapis.com \
   run.googleapis.com \
   cloudfunctions.googleapis.com \
   firestore.googleapis.com \
   appengine.googleapis.com \
   cloudbuild.googleapis.com \
   artifactregistry.googleapis.com

This application uses several Google Cloud services, and you must enable each of the APIs for these services.

The APIs being enabled:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2f60a64fc41bf11e` | Provenance: `extracted_page`

- The [Workflows API](https://cloud.google.com/workflows/docs/reference/rest) manages the definitions of workflows. A workflow will run the primary process when a new image is uploaded.
   - The [Workflows Executions API](https://cloud.google.com/workflows/docs/reference/executions/rest) manages executions of workflows.
   - The [Eventarc API](https://cloud.google.com/eventarc/docs/reference/rest) manages Eventarc configuration. Eventarc will be used to detect images added to and deleted from a Cloud Storage bucket.
   - The [Cloud Tasks API](https://cloud.google.com/tasks/docs/reference/rest) creates and manages distributed tasks. A task will be created by the workflow to cause a thumbnail to be created.
   - The [Cloud Scheduler API](https://cloud.google.com/scheduler/docs/reference/rest) creates and manages scheduled cron jobs. A scheduled job will be used to create a collage for the latest images.
   - The [Cloud Storage API](https://cloud.google.com/storage/docs/json_api) creates and manages Cloud Storage buckets and objects.
   - The [Cloud Vision API](https://cloud.google.com/vision/docs/reference/rest) enables access to Google's machine learning vision features.
   - The [Cloud Run API](https://cloud.google.com/run/docs/reference/rest) creates and manages Cloud Run services. Cloud Run services are provided to create a thumbnail, delete an image, and create a collage.
   - The [Cloud Functions API](https://cloud.google.com/functions/docs/reference/rest) creates and manages functions. A function is used to extract information from the Cloud Vision response.
   - The [Firestore API](https://cloud.google.com/firestore/docs/reference/rest) creates and manages Firestore databases.
   - The [App Engine

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `4661dda1b1060d8b` | Provenance: `extracted_page`

API](https://cloud.google.com/appengine/docs/admin-api/reference/rest) creates and manages App Engine applications. The App Engine API is required to enable Firestore.
   - The [Cloud Build API](https://cloud.google.com/build/docs/api/reference/rest) manages application builds.
   - The [Artifact Registry API](https://cloud.google.com/artifact-registry/docs/reference/rest) manages build artifacts and registries.

### Create Cloud Storage buckets

1. In Cloud Shell, create a Cloud Storage bucket for uploading images:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage buckets create \
   --location={{{project\_0.default\_region|set at lab start}}} gs://${UPLOAD\_BUCKET}
   gcloud storage buckets update \
   gs://${UPLOAD\_BUCKET} --uniform-bucket-level-access
   gcloud storage buckets add-iam-policy-binding \
   gs://${UPLOAD\_BUCKET} \
   --member=allUsers --role=roles/storage.objectViewer

These commands create a public regional bucket with uniform access. Each time an image is copied to the bucket, a workflow will be started to analyze the photo and store the metadata and a thumbnail image.
2. Create a second Cloud Storage bucket for images generated by the image applications:

export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage buckets create \
   --location={{{project\_0.default\_region|set at lab start}}} gs://${GENERATED\_BUCKET}
   gcloud storage buckets update \
   gs://${GENERATED\_BUCKET} --uniform-bucket-level-access
   gcloud storage buckets add-iam-policy-binding \
   gs://${GENERATED\_BUCKET} \
   --member=allUsers --role=roles/storage.objectViewer
3. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Storage > Buckets**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `1434c6aab82c3681` | Provenance: `extracted_page`

The two buckets that you created are shown.

Click *Check my progress* to verify the objective.
   Create Cloud Storage buckets

## Task 2. Create the Firestore database

In this task, you create the [Firestore](https://cloud.google.com/firestore) database that will store image metadata.

### Create the database

1. To create the Firestore database, in Cloud Shell, run the following command:

export FIRESTORE\_LOCATION={{{project\_0.default\_region|set at lab start}}}
   gcloud firestore databases create \
   --location=${FIRESTORE\_LOCATION} \
   --type=firestore-native

A Firestore collection named **images** will be used to store image metadata. The collage service will search the database to find the most recent images with thumbnails to create the collage.

After the database is created, you must create an index to support this search.

### Create the Firestore composite index

A [Firestore composite index](https://cloud.google.com/firestore/docs/concepts/index-overview?&_ga=2.264316239.-1547465231.1659479797#composite_indexes) is used when you need a single query to reference multiple fields.

1. To create the composite index, run the following command:

gcloud firestore indexes composite create \
   --collection-group=images \
   --field-config field-path=thumbnail,order=descending \
   --field-config field-path=created,order=descending \
   --async

This index will let the collage service find the most recent images that have thumbnails.

The *--async* parameter indicates that you do not want to wait for the operation to complete.
2. On the Google Cloud console title bar, in the **Search** field, type **Firestore**, click **Search**, and then click **Firestore**.
3. Click on your database id `(default)` and from the left pane click **Indexes**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `b7b6185a006af430` | Provenance: `extracted_page`

You should see that the index on the *images* collection is being created.

**Note:** Creating the search index may take several minutes. You can continue with the lab before the index creation is completed.

Click *Check my progress* to verify the objective.
   Create the Firestore database and composite index

## Task 3. Create the thumbnail task queue

In this task, you create a [Cloud Tasks](https://cloud.google.com/tasks) queue for requesting thumbnail creation by the create-thumbnail service.

1. To create the task queue, in Cloud Shell, enter the following command:

export QUEUE\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud tasks queues create thumbnail-task-queue \
   --location=${QUEUE\_REGION}
2. On the Google Cloud console title bar, in the **Search** field, type **Cloud Tasks**, click **Search**, and then click **Cloud Tasks**.

The queue named *thumbnail-task-queue* has been created.

Click *Check my progress* to verify the objective.
   Create the Cloud Tasks queue

## Task 4. Deploy the Cloud Run services

In this task, you build and deploy the Cloud Run services that will be used by the image application.

### Clone the source code repository

1. In Cloud Shell, clone the git repository:

git clone --depth=1 https://github.com/GoogleCloudPlatform/training-data-analyst
2. Create a soft link shortcut to the root directory for this lab:

ln -s ~/training-data-analyst/courses/orchestration-and-choreography/lab1 ~/code

### Create a repository in Artifact Registry

[Artifact Registry](https://cloud.google.com/artifact-registry) is the next generation of *Container Registry*. You can store build artifacts inside an Artifact Registry repository.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `06edd2d37938da91` | Provenance: `extracted_page`

1. To create an Artifact Registry repository for [Docker](https://www.docker.com/) images, in Cloud Shell, run the following command:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud artifacts repositories create ${REPO\_NAME} \
   --location=${REPO\_REGION} --repository-format=docker

### Build and deploy the create-thumbnail service

The thumbnail service creates a thumbnail for an uploaded image and stores it in the generated-images bucket.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, Navigate to `~/code/cloud-run/create-thumbnail` and examine the files for the *create-thumbnail* service.

The directory contains three files:

- ***package.json*** holds metadata relevant to building your [Node.js](https://nodejs.org/) application. It defines the command that starts the application (*node index.js*) and specifies the versions of packages used by the code.
   - **Dockerfile** specifies the starting image () and contains the list of commands that are run to build the container image that will host our service. The installation includes installing [Imagemagick](https://imagemagick.org/), which will be used to create thumbnail images from uploaded images.
   - **index.js** contains the code for the service.
3. Click **Open Terminal**.
4. To build the create-thumbnail service Docker image using [Cloud Build](https://cloud.google.com/build), in Cloud Shell, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `38c48d995ed87ce1` | Provenance: `extracted_page`

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   cd ~/code/cloud-run/create-thumbnail
   gcloud builds submit \
   . \
   --tag ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${THUMBNAIL\_SERVICE\_NAME}

The service is built and stored in the Artifact Registry repository.
5. To deploy the service using [Cloud Run](https://cloud.google.com/run), in Cloud Shell, run the following commands:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/create-thumbnail
   gcloud config set run/region ${THUMBNAIL\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${THUMBNAIL\_SERVICE\_NAME} \
   --image ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${THUMBNAIL\_SERVICE\_NAME} \
   --no-allow-unauthenticated \
   --memory=1Gi \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

The *generated-images* bucket name is passed to the application using an environment variable.

### Build and deploy the collage service

The collage service combines the most recently uploaded images into a collage and stores the collage in the generated images bucket.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/cloud-run/create-collage` and examine the files for the *create-collage* service.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `4c4ede5da8d7b7fe` | Provenance: `extracted_page`

This directory contains three files: *package.json*, *index.js*, and *Dockerfile*.
3. Click **Open Terminal**.
4. To build and deploy the create-collage service Docker image, in Cloud Shell, run the following commands:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export COLLAGE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export COLLAGE\_SERVICE\_NAME=create-collage
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/create-collage
   gcloud builds submit \
   . \
   --tag ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${COLLAGE\_SERVICE\_NAME}
   gcloud config set run/region ${COLLAGE\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${COLLAGE\_SERVICE\_NAME} \
   --image ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${COLLAGE\_SERVICE\_NAME} \
   --no-allow-unauthenticated \
   --memory=1Gi \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

### Build and deploy the delete image service

The delete image service removes the thumbnail image from the generated images bucket and deletes the image metadata from the database.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/cloud-run/delete-image` and examine the files for the *delete-image* service.

This directory only contains two files: *package.json* and *index.js*. There's no *Dockerfile*.

Instead of building and publishing the container manually, this lab relies on [Google Cloud Buildpacks](https://github.com/GoogleCloudPlatform/buildpacks) to automatically build the container.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `aaa3a2776f2d2a78` | Provenance: `extracted_page`

Also note that the service parses the request as a [CloudEvent](https://cloud.google.com/eventarc/docs/cloudevents). Eventarc sends events using the standard CloudEvent format.
3. Click **Open Terminal**.
4. To build and deploy the *delete-image* service to *Cloud Run* using *Google Cloud Buildpacks*, in Cloud Shell, run the following commands:

export DELETE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export DELETE\_SERVICE\_NAME=delete-image
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/delete-image
   npm install
   gcloud config set run/region ${DELETE\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${DELETE\_SERVICE\_NAME} \
   --source . \
   --no-allow-unauthenticated \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

*gcloud run deploy* warns that an *Artifact Registry* Docker repository must be created for images created by *Google Cloud Buildpacks*.
5. When asked if you want to continue, enter `Y`.

### Examine the artifact repositories and Cloud Run services

1. On the Google Cloud console title bar, in the **Search** field, type **Artifact Registry**, click **Search**, and then click **Artifact Registry**.

The repository you created (*image-app-repo*) and the repository created by Google Cloud Buildpacks (*cloud-run-source-deploy*) are in the Artifact Registry.
2. Click **image-app-repo**.

Stored in *image-app-repo* are the Docker images you just built for the *create-collage* and *create-thumbnail* services.
3. Return to **Artifact Registry > Repositories**, and then click **cloud-run-source-deploy**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2f0d9ec483885442` | Provenance: `extracted_page`

The repository contains the *delete-image* Docker image that was automatically created by Google Cloud Buildpacks.
4. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**.

All three services have been deployed.

Click *Check my progress* to verify the objective.
   Create the repository and deploy the Cloud Run services

## Task 5. Create a function to parse the Cloud Vision response

In this task, you create a [Cloud Run function](https://cloud.google.com/functions) to parse the image data returned by the *Cloud Vision* API.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Editor, navigate to `~/code/cloud-functions/extract-image-metadata` and examine the files for the *extract-image-metadata* function.

The Node.js service contains *index.js* and *package.json* files. Cloud Run functions automatically uses *Buildpacks* to create the container, so no Dockerfile is required.
3. Click **Open Terminal**.
4. To deploy the function, in Cloud Shell, run the following command:

export EXTRACT\_FUNCTION\_REGION={{{project\_0.default\_region|set at lab start}}}
   export EXTRACT\_FUNCTION\_NAME=extract-image-metadata
   cd ~/code/cloud-functions/${EXTRACT\_FUNCTION\_NAME}
   gcloud config set functions/region ${EXTRACT\_FUNCTION\_REGION}
   gcloud functions deploy ${EXTRACT\_FUNCTION\_NAME} \
   --gen2 \
   --source . \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --entry-point=extract\_image\_metadata \
   --trigger-http \
   --no-allow-unauthenticated

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `2ac7b537a4093d3d` | Provenance: `extracted_page`

**Note:** If the deploy indicates that repository metadata could not be retrieved, try a few more times until the function deployment works.
5. On the Google Cloud console title bar, in the **Search** field, type **Cloud Run functions**, click **Search**, and then click **Cloud Run functions**.

The *extract-image-metadata* function has been deployed.

Click *Check my progress* to verify the objective.
   Create the function to parse the Cloud Vision response

## Task 6. Create the workflow

In this task, you create a workflow to orchestrate your service and API calls.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/workflows` and examine the *image-add-workflow.yaml* [YAML](https://yaml.org/) file.

The workflow specifies a series of steps to be performed when the workflow is initiated. Here are the non-logging steps:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `52582d763ede7b1e` | Provenance: `extracted_page`

- *init* assigns variables that will be used in the workflow. *bucket* and *filename* are populated with values passed by Eventarc when the workflow is called. *projectId* gets the project ID value from an environment variable that is automatically populated for a workflow.
   - *imageAnalysisCall* calls the Cloud Vision API to analyze the uploaded image.
   - *extractImageMetadata* calls a Cloud Run function to extract the important information out of the Cloud Vision API call response.
   - *checkSafety* exits the workflow when the Cloud Vision API determines that the image is unsafe.
   - *storeMetadata* calls the Firestore API to store the image metadata.
   - *getThumbnailService* calls a [Cloud Run connector](https://cloud.google.com/workflows/docs/reference/googleapis/run/v2/projects.locations.services/get) to find the URL of the create-thumbnail Cloud Run service.
   - *queueThumbnail* uses a [Cloud Tasks connector](https://cloud.google.com/workflows/docs/reference/googleapis/cloudtasks/v2/projects.locations.queues.tasks/create) to create a task to asynchronously call the thumbnail service.
   - *completed* ends the workflow, returning the identifier of the workflow execution.
3. Click **Open Terminal**.
4. The `workflows-sa` service account and its **roles/iam.serviceAccountUser** self-impersonation permission (so *Cloud Tasks* can send requests using the workflow service account identity) are pre-configured for this lab. To add the remaining workflow permissions, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `221db6393cd32ba7` | Provenance: `extracted_page`

export WORKFLOWS\_SA=workflows-sa
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/datastore.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudtasks.enqueuer" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/logging.logWriter" \
   --condition=None

The roles permit the following functionality:

- **roles/datastore.user** lets the workflow write documents to Firestore.
   - **roles/cloudtasks.enqueuer** lets the workflow create a Cloud Task.
   - **roles/logging.logWriter** lets the workflow log variables to Cloud Logging.
5. To add permissions to call the function and Cloud Run service, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `57603a4d2ed2fca5` | Provenance: `extracted_page`

export WORKFLOWS\_SA=workflows-sa
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   export THUMBNAIL\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export EXTRACT\_FUNCTION\_NAME=extract-image-metadata
   gcloud functions add-iam-policy-binding ${EXTRACT\_FUNCTION\_NAME} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudfunctions.invoker"
   gcloud run services add-iam-policy-binding ${THUMBNAIL\_SERVICE\_NAME} \
   --region=${THUMBNAIL\_SERVICE\_REGION} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.viewer"
   gcloud run services add-iam-policy-binding ${THUMBNAIL\_SERVICE\_NAME} \
   --region=${THUMBNAIL\_SERVICE\_REGION} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"

If asked, Would you like to run this command and additionally grant permission to invoke function [extract-image-metadata] (Y/n)?, enter `Y`.

These additional roles permit the following functionality:

- **roles/cloudfunctions.invoker** lets the workflow call the function that extracts the metadata from the Cloud Vision response.
   - **roles/run.viewer** lets the workflow query the thumbnail service details.
   - **roles/run.invoker** lets the workflow service account call the thumbnail service. The service account will be used by *Cloud Tasks* when calling the service.
6. To deploy the workflow, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `0de7cae836eec9c5` | Provenance: `extracted_page`

export WORKFLOW\_NAME=image-add-workflow
   export WORKFLOW\_REGION={{{project\_0.default\_region|set at lab start}}}
   export WORKFLOWS\_SA=workflows-sa
   cd ~/code/workflows
   gcloud workflows deploy ${WORKFLOW\_NAME} \
   --source=${WORKFLOW\_NAME}.yaml \
   --location=${WORKFLOW\_REGION} \
   --service-account="${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com"

**Note:** If the command fails with Workflows service agent does not exist. Re-deploy the workflow.
7. On the Google Cloud console title bar, in the **Search** field, type **Workflows**, click **Search**, and then click **Workflows**.
8. Click the **Pin** icon next to **Workflows**.
9. Click **image-add-workflow**, and then click the **Source** tab.

The left pane displays the code for the workflow, and the right pane displays a flow visualization for the steps of the workflow.

Click *Check my progress* to verify the objective.
   Create the workflow

## Task 7. Create an Eventarc trigger to start the workflow

In this task, you will create an [Eventarc](https://cloud.google.com/eventarc) trigger that runs the workflow when a file is added to the *uploaded-images* bucket.

1. The `workflow-trigger-sa` service account is pre-configured for this lab. To grant it the necessary permissions, in Cloud Shell, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `680ac60df69741a5` | Provenance: `extracted_page`

export WORKFLOW\_TRIGGER\_SA=workflow-trigger-sa
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/workflows.invoker" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member "serviceAccount:${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver" \
   --condition=None

These commands grant the *workflow-trigger-sa* service account roles to receive events and invoke workflows.
2. To grant the Cloud Storage service account permission to create events, run the following commands:

export PROJECT\_NUMBER=$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)")
   gcloud beta services identity create --service=storage.googleapis.com --project=$GOOGLE\_CLOUD\_PROJECT
   gcloud projects add-iam-policy-binding $GOOGLE\_CLOUD\_PROJECT \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role='roles/pubsub.publisher' \
   --condition=None

These commands retrieve the Cloud Storage service account and add the permission to publish Pub/Sub events.
3. To create the trigger, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `703a261d32f9383c` | Provenance: `extracted_page`

export WORKFLOW\_TRIGGER\_REGION={{{project\_0.default\_region|set at lab start}}}
   export WORKFLOW\_NAME=image-add-workflow
   export WORKFLOW\_REGION={{{project\_0.default\_region|set at lab start}}}
   export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export WORKFLOW\_TRIGGER\_SA=workflow-trigger-sa
   gcloud eventarc triggers create image-add-trigger \
   --location=${WORKFLOW\_TRIGGER\_REGION} \
   --destination-workflow=${WORKFLOW\_NAME} \
   --destination-workflow-location=${WORKFLOW\_REGION} \
   --event-filters="type=google.cloud.storage.object.v1.finalized" \
   --event-filters="bucket=${UPLOAD\_BUCKET}" \
   --service-account="${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com"

This trigger will call the workflow whenever a file is written to the *uploaded-images* bucket.

**Note:** If you receive a permissions propagation error when creating the trigger, a permission may not have been propagated to Eventarc yet. Retrying the trigger creation once or twice should work.

Click *Check my progress* to verify the objective.
   Create the Eventarc trigger to start the workflow

## Task 8. Test the add image workflow

In this task, you test the steps that occur when an image is added to the *uploaded-images* bucket.

1. To upload an image to the *uploaded-images* bucket, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=neon.jpg
   gcloud storage cp ~/code/images/${IMAGE\_NAME} gs://${UPLOAD\_BUCKET}

When the upload finishes, Eventarc detects the upload and starts the workflow.
2. In the Google Cloud console, in the **Navigation menu** (), navigate to **Workflows > Workflows**.
3. Click **image-add-workflow**, and then click the **Executions** tab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `b6718f7e4b63fd27` | Provenance: `extracted_page`

You should soon see a workflow execution.

**Note:** It may take a minute or two for the execution to start.
4. Click the **execution ID** to open the **Execution Details** page.

This page shows the details of the workflow execution.

The Input pane shows the contents of the Cloud Storage event that was sent by the Eventarc trigger.

The Output pane shows the values that were returned at the end of the workflow.

The Logs pane shows log entries created by the workflow.
5. On the Google Cloud console title bar, in the **Search** field, type **Cloud Run functions**, click **Search**, and then click **Cloud Run functions**.
6. Click **extract-image-metadata**.

This dashboard shows details about the function used to extract the information from the Cloud Vision response.
7. Click the **Logs** tab.

Logged data from the function execution is found here. The labels and text for the image were logged.
8. On the Google Cloud console title bar, in the **Search** field, type **Firestore**, click **Search**, and then click **Firestore**.
9. Click **(default)**.

The images collection should show a document named **neon.jpg** that was written by the workflow. The labels attached to the image and the text found within the image are shown.
10. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**, and then click **create-thumbnail**.

This dashboard shows information about the *create-thumbnail* service.
11. Click the **Logs** tab.

Data logged from the service execution is found here.
12. In Cloud Shell, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `b08d091d9320320f` | Provenance: `extracted_page`

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
    export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
    export IMAGE\_NAME=neon.jpg
    echo "uploaded image: https://storage.googleapis.com/${UPLOAD\_BUCKET}/${IMAGE\_NAME}"
    echo "generated image: https://storage.googleapis.com/${GENERATED\_BUCKET}/${IMAGE\_NAME}"
    echo "Listing of generated-images bucket:"
    gcloud storage ls gs://${GENERATED\_BUCKET}

The *generated-images* bucket should have a thumbnail created by the *create-thumbnail* service. You can click the links within Cloud Shell to open a new tab and see the uploaded and generated images.

**Note:** It may take a short time before the generated image shows up in the bucket and listing.

Click *Check my progress* to verify the objective.
    Test the add image workflow

## Task 9. Add a scheduled job to create a collage

In this task, you will create a [Cloud Scheduler](https://cloud.google.com/scheduler) job to periodically create a collage of the most recently uploaded photos.

### Upload images

1. To upload more images to the *uploaded-images* bucket, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage cp ~/code/images/alley.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/desktop.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/rainbow.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/vegas.jpg \
   gs://${UPLOAD\_BUCKET}

The workflow will run for each image, resulting in a thumbnail for each image.
2. The `collage-schedule-sa` service account is pre-configured for this lab. To grant it permission to call the `create-collage` service, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `40bfb93c274ff089` | Provenance: `extracted_page`

export COLLAGE\_SCHED\_SA=collage-schedule-sa
   export COLLAGE\_SERVICE=create-collage
   export COLLAGE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud run services add-iam-policy-binding ${COLLAGE\_SERVICE} \
   --region=${COLLAGE\_SERVICE\_REGION} \
   --member="serviceAccount:${COLLAGE\_SCHED\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"
3. To retrieve the service URL for the *create-collage* service, in Cloud Shell, run the following command:

export SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export SERVICE\_NAME=create-collage
   gcloud run services describe ${SERVICE\_NAME} \
   --platform managed \
   --region ${SERVICE\_REGION} \
   --format 'value(status.url)'

Copy the URL into the clipboard. You will need this URL when creating the scheduled job.
4. On the Google Cloud console title bar, in the **Search** field, type **Cloud Scheduler**, click **Search**, and then click **Cloud Scheduler**.
5. Click **+Create Job**.
6. Specify the following schedule settings:

| Property | Value |
   | --- | --- |
   | Name | **collage-schedule** |
   | Region | *select* |
   | Frequency | **\* \* \* \* \*** |
   | Timezone | search for **UTC** and then select **Coordinated Universal Time (UTC)** |

The frequency specifies the schedule in **unix-cron** format. **\* \* \* \* \*** specifies that the job will run once a minute.

The frequency of once a minute is chosen for ease of testing.
7. Click **Continue**, and then select the **Target type** of **HTTP**.
8. Specify the following execution settings:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `27e04d4d5538720e` | Provenance: `extracted_page`

| Property | Value |
   | --- | --- |
   | URL | *paste the create-collage service URL* |
   | HTTP method | select **POST** |
   | Auth header | select **Add OIDC token** |
   | Service account | select **collage-schedule-sa** |
   | Audience | *paste the create-collage service URL* |
9. Click **Continue**, and then click **Create**.

The *collage-schedule* job is displayed on the Cloud Scheduler Jobs page.

The job should run within a minute.
10. Click **Refresh** until the *collage-schedule* job shows a check mark, indicating success.

Click *Check my progress* to verify the objective.
Add a scheduled job to create the collage

1. In Cloud Shell, run the following commands:

export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=collage.png
   echo "generated collage: https://storage.googleapis.com/${GENERATED\_BUCKET}/${IMAGE\_NAME}"
   echo "Listing of generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}

The *generated-images* bucket should now include the *collage.png* file. You can click the "generated collage" link within Cloud Shell to open a new tab and see the collage.

A file copied into Cloud Storage is available immediately after the file upload process completes, so the link should work immediately after the scheduled job completes. When you list the bucket contents, the file may not show up until a short time later.

## Task 10. Trigger a service to delete image files and metadata

In this task, you will create an Eventarc trigger to remove the associated thumbnail image and remove the Firestore document when an image is deleted from the *uploaded-images* bucket.

### Create service account and manage roles

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `8bdb39cd4c2b959f` | Provenance: `extracted_page`

1. The `delete-image-trigger-sa` service account is pre-configured for this lab. To grant the *delete-image* trigger the necessary permissions, in Cloud Shell, run the following command:

export DELETE\_TRIGGER\_SA=delete-image-trigger-sa
   export DELETE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export DELETE\_SERVICE=delete-image
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member "serviceAccount:${DELETE\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver" \
   --condition=None
   gcloud run services add-iam-policy-binding ${DELETE\_SERVICE} \
   --region=${DELETE\_SERVICE\_REGION} \
   --member="serviceAccount:${DELETE\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"

These commands grant the *delete-image-trigger-sa* service account permissions to receive events and invoke the *delete-image* service.
2. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run**, and then click **delete-image**.
3. On the Service details page, click the the **Triggers** tab.
4. Click **+ Add Trigger**, and then select **Cloud Storage trigger**.
5. Specify the following trigger settings:

| Property | Value |
   | --- | --- |
   | Trigger name | **image-delete-trigger** |
   | Event type | select **google.cloud.storage.object.v1.deleted** |
   | Bucket | click **Browse**, then select the **uploaded-images** bucket, and then click **Select** |
   | Service account | select the **delete-image-trigger-sa** service account |
   | Service URL path | **/** |
6. The required Pub/Sub role is pre-configured for this lab (click **Grant** only if prompted).
7. Click **Save Trigger**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `0ed30b31bb21bd72` | Provenance: `extracted_page`

This trigger will call the *delete-image* service whenever a file is deleted from the *uploaded-images* bucket.

**Note:** If you get an error message indicating that a region violates a constraint on the trigger resource, it is possible that you have selected the incorrect Cloud Storage bucket. Try the creation process again, and confirm the selection of the uploaded-images bucket.

Click *Check my progress* to verify the objective.
Trigger a service to delete image files and metadata

### Test image deletion

1. To list an image in the Cloud Storage buckets and the corresponding document in Firestore, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   echo "Listing of image in uploaded-images bucket:"
   gcloud storage ls gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}
   echo "Listing of image in generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}/${IMAGE\_NAME}
   echo "Image document in Firestore:"
   curl -q -s -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -X GET "https://firestore.googleapis.com/v1/projects/${GOOGLE\_CLOUD\_PROJECT}/databases/(default)/documents/images/${IMAGE\_NAME}"

These commands display the Cloud Storage and Firestore details for a single image. Next, we remove that image.
2. To delete an image in the *uploaded-images* bucket, run the following command:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   gcloud storage rm gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `edaf5c9c5ebfd98a` | Provenance: `extracted_page`

Eventarc will detect the removed file and call the *image-delete* service, which removes the thumbnail and Firestore document.
3. To check whether the thumbnail and Firestore document have been removed, run the same commands you ran earlier:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   echo "Listing of image in uploaded-images bucket:"
   gcloud storage ls gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}
   echo "Listing of image in generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}/${IMAGE\_NAME}
   echo "Image document in Firestore:"
   curl -q -s -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET "https://firestore.googleapis.com/v1/projects/${GOOGLE\_CLOUD\_PROJECT}/databases/(default)/documents/images/${IMAGE\_NAME}"

The items have been removed.
4. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**, and then click **delete-image**.
5. Click **Logs**.

The logs for the *delete-image* service show that the thumbnail was deleted from the *generated-images* bucket, and the Firestore document was deleted from the database.

## Congratulations!

You successfully used Eventarc to trigger services and workflows. You orchestrated services and APIs using Workflows. You created and used a distributed task queue using Cloud Tasks. Finally, you created a job to run a service using Cloud Scheduler.

### Next Steps/Learn More

### [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/465/labs/652674
ID: `fedc4cb63de0576d` | Provenance: `extracted_page`

- Learn how you can use [Cloud Run](https://cloud.google.com/run) to build your own applications in our [Application Development with Cloud Run](https://skills.google/course_templates/371) course.
- Find out more about how Google Cloud enables serverless architectures with videos from the [Serverless Expeditions](http://goo.gle/ServerlessExpeditions) team!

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

**Manual Last Updated November 11, 2026**
**Lab Last Tested November 11, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

## 22. Quiz: Choreography and Orchestration (`quiz`)
Sources: https://partner.skills.google/paths/82/course_templates/465/quizzes/652675

### [page] Choreography and Orchestration - Quiz: Choreography and Orchestration | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/quizzes/652675
ID: `6d9631b3349f1f99` | Provenance: `extracted_page`

# Choreography and Orchestration - Quiz: Choreography and Orchestration | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/quizzes/652675

### Quiz: Choreography and Orchestration

Previous

Next

## 23. Module summary (`video`)
Sources: https://partner.skills.google/paths/82/course_templates/465/video/652676, https://www.youtube.com/watch?v=OXa1wRW-5TM

### [page] Choreography and Orchestration - Module summary | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652676
ID: `1177838317df2945` | Provenance: `extracted_page`

# Choreography and Orchestration - Module summary | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652676

Previous

Mark as completed
Next

### [video_transcript] Video OXa1wRW-5TM
Source: https://www.youtube.com/watch?v=OXa1wRW-5TM
Time: 0.0-34.28s | https://www.youtube.com/watch?v=OXa1wRW-5TM&t=0s
ID: `fe85d0d75a5526dc` | Provenance: `whisper_hq`

You've reached the end of the course Service Orchestration and Choreography in Google Cloud. In this module, Choreography and Orchestration, you learned about two popular microservices coordination patterns, Choreography and Orchestration, and you learned when you should use each pattern. You learned about how PubSub and Event Arc support Choreography and how Workflows allows for Service Orchestration. We also discussed Cloud Tasks and Cloud Scheduler. We finished with a lab that demonstrated these patterns and used these application integration services to build an application.

## 24. Course Resources (`document`)
Sources: https://partner.skills.google/paths/82/course_templates/465/documents/652677

### [page] Course Resources - Course Resources | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/documents/652677
ID: `624e4acf56f844dd` | Provenance: `extracted_page`

# Course Resources - Course Resources | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/documents/652677

Download document

Previous

Next

### [recovered_document] document: 652677
Source: https://partner.skills.google/paths/82/course_templates/465/documents/652677
ID: `72b8ff1c68e9b230` | Provenance: `recovered_local_resource`

## Page 1

Service Orchestration and
Choreography on Google Cloud
Course Resources
____
Access the following PDF documents to view the lecture content for this course.
Note that documentation and resource links referenced in the videos can be accessed in
these documents.
Module 0: Course Introduction
Module 1: Introduction to Microservices
Module 2: Event-Driven Applications
Module 3: Choreography and Orchestration

