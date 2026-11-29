# Challenges of microservices architectures

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `video_652658` (kind: `video`, order: 5)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/465/video/652658, https://www.youtube.com/watch?v=hYDwVrxCvec

## [page] Introduction to Microservices - Challenges of microservices architectures | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652658
ID: `c6498964c68f246e` | Provenance: `extracted_page`

# Introduction to Microservices - Challenges of microservices architectures | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652658

Previous

Mark as completed
Next

## [video_transcript] Video hYDwVrxCvec
Source: https://www.youtube.com/watch?v=hYDwVrxCvec
Time: 0.0-118.02s | https://www.youtube.com/watch?v=hYDwVrxCvec&t=0s
ID: `9c071bffda1e9317` | Provenance: `whisper_hq`

The microservices architecture is a common architecture for new enterprise applications being developed today. However, microservices architectures also provide significant challenges. In a microservices architecture, each microservice tends to be simpler and easier to understand than the monolithic application. Each service can be developed, deployed, and tested separately. However, having more deployable entities creates a greater operational burden for an organization. The operations team must manage tens, hundreds, or thousands of microservices. Automated builds, testing, and deployments are crucial to maintaining the health and efficiency of your applications and your operational team. With so many services, it's also important to maintain consistent logging, reporting, security, and authorization for your services. A microservices architecture includes the communication between microservices, which can be complex. If you do not design your systems well, it can be difficult to understand the spider web of communication between microservices. Microservices can also introduce communication latency. For a monolith, calls between components are typically in the same process, running on the same hardware. With microservices, calls between services happen across the network, which can be thousands of times slower. When a business operation requires many microservice calls, the latency can be significant. While unit testing for each microservice can be straightforward, Integration testing is typically more challenging. The distributed nature of microservices often means that testing the entire system requires modeling the entire production deployment. Debugging a microservices architecture can also be difficult.

## [video_transcript] Video hYDwVrxCvec
Source: https://www.youtube.com/watch?v=hYDwVrxCvec
Time: 118.02-145.56s | https://www.youtube.com/watch?v=hYDwVrxCvec&t=118s
ID: `65d03912690a25a7` | Provenance: `whisper_hq`

If an application consists of many microservices, and each microservice creates its own logs, tracing calls that span many microservices can be challenging. Microsofting microservices requires a commitment to automation and operational excellence. The benefits of microservices generally outweigh the challenges, and we will see how service orchestration and choreography can reduce the complexity of microservice-based applications.

