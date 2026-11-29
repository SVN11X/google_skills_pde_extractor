# Benefits of event-driven applications

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `video_652663` (kind: `video`, order: 10)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/465/video/652663, https://www.youtube.com/watch?v=cuhwzy-DFD0

## [page] Event-Driven Applications - Benefits of event-driven applications | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652663
ID: `013acbbc4d1f4d52` | Provenance: `extracted_page`

# Event-Driven Applications - Benefits of event-driven applications | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652663

Previous

Mark as completed
Next

## [video_transcript] Video cuhwzy-DFD0
Source: https://www.youtube.com/watch?v=cuhwzy-DFD0
Time: 0.14-121.02s | https://www.youtube.com/watch?v=cuhwzy-DFD0&t=0s
ID: `836e385530370227` | Provenance: `whisper_hq`

There are several benefits of event-driven applications. A centralized event service can simplify the auditing and control for a distributed application. A log of immutable events can be used for auditing purposes. Events can provide a timed, ordered record of every change to the state of an application. A centralized event service can also help you control access to particular services and data. By requiring authentication and authorization at the event service, you can limit access to each of your event-based services. When using an event intermediary, the producer and consumer of an event are decoupled. Services can create an event without having to send direct requests to any services that consume the event. Services can also consume an event without knowing anything about the service that generated the event. This decoupling means that there's no point-to-point spiderweb of communication. Each event travels through the event intermediary, which routes the event to the correct consumer or consumers. A producer or consumer is only required to know the format of a specific event. An extra benefit of this decoupling is that new event consumers can be added to your application without modifying any existing services. Microservices applications are sometimes designed to use synchronous request-response calls. The health of a service is affected by the health of the services that it calls, directly or indirectly. When a single service fails, it can bring down your entire application. With an event based architecture, events are generated asynchronously and events are created without waiting for a response. An architecture can be designed to survive the temporary loss of a service. Events sent to the unhealthy service

## [video_transcript] Video cuhwzy-DFD0
Source: https://www.youtube.com/watch?v=cuhwzy-DFD0
Time: 121.02-160.84s | https://www.youtube.com/watch?v=cuhwzy-DFD0&t=121s
ID: `5b2c5f9eecc2d472` | Provenance: `whisper_hq`

can be replayed or re-delivered when the service comes back up. This asynchronous handling of events leads to more resilient applications. When services are asynchronous, push-based messaging allows clients to receive updates without needing to continuously pull remote services. When using a polling model, consumers must continuously pull to determine when there's work to be done. Pulling typically leads to increased network I.O. and unnecessary delays in processing. A push-based model allows consumers to automatically be notified when there are events to be consumed. Events are efficiently routed to consumers.

