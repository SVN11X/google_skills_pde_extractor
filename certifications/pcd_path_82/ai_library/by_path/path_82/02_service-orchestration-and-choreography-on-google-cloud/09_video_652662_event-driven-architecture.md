# Event-driven architecture

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `video_652662` (kind: `video`, order: 9)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/465/video/652662, https://www.youtube.com/watch?v=D5i8Oct0umA

## [page] Event-Driven Applications - Event-driven architecture | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652662
ID: `bea66b9c81b5f611` | Provenance: `extracted_page`

# Event-Driven Applications - Event-driven architecture | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652662

Previous

Mark as completed
Next

## [video_transcript] Video D5i8Oct0umA
Source: https://www.youtube.com/watch?v=D5i8Oct0umA
Time: 0.11-115.91s | https://www.youtube.com/watch?v=D5i8Oct0umA&t=0s
ID: `ccab72b3a8cb9c3f` | Provenance: `whisper_hq`

Many applications built using microservices will benefit from an event-driven architecture. Before we discuss event-driven architecture, we must understand events. An event is a record of something that has happened. Examples of events are an employee logging into an application, or a product being added to a shopping cart. That definition may seem obvious. However, when we are discussing event-driven architectures, there are other important attributes of events. First, an event is typically treated as an immutable fact. It's an historical record of an occurrence, and it should not be modified or deleted. Second, an event can be generated even if it's never consumed. Many applications that produce events don't know whether the events they generate are ever consumed. Third, an event can be persisted indefinitely and can be consumed as many times as necessary. A single event can be consumed by many services, allowing event processing to occur in parallel. As discussed earlier, the spider web of point-to-point communication between microservices can be a challenge. Each service must know how to communicate with all downstream services. communication tends to introduce coupling between the microservices. An event-driven architecture inserts an event intermediary between the services. When a service acts as an event producer, it sends events to the intermediary. It isn't necessary for the service to know anything about the services that are consuming the events. A service can also act as an event consumer, receiving events from the intermediary. Event consumers understand how to handle an event. The consumers do not have to know any details about the event producer.

