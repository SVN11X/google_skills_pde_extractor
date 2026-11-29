# Should I use choreography or orchestration?

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `video_652670` (kind: `video`, order: 17)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/465/video/652670, https://www.youtube.com/watch?v=xX-zP8FxDqg

## [page] Choreography and Orchestration - Should I use choreography or orchestration? | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652670
ID: `ef3f59a81fdf2469` | Provenance: `extracted_page`

# Choreography and Orchestration - Should I use choreography or orchestration? | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652670

Previous

Mark as completed
Next

## [video_transcript] Video xX-zP8FxDqg
Source: https://www.youtube.com/watch?v=xX-zP8FxDqg
Time: 0.05-105.77s | https://www.youtube.com/watch?v=xX-zP8FxDqg&t=0s
ID: `de6a3b63b34e5769` | Provenance: `whisper_hq`

Now that you've learned how choreography and orchestration work in Google Cloud, which pattern is better, choreography or orchestration? Like many application architecture decisions, the answer is it depends. The better question is, when should I use choreography, and when should I use orchestration? When you use event-based choreography, you rely on the receiving service to control the communication. When Service A completes some work and sends an event, Service A has no idea whether any other service will act on that event. It is not the responsibility of Service A to know whether any downstream service or services are consuming the event. Using EventArc, most Google Cloud or custom services can act as an event producer. A receiver of an event, though, must understand the details of the event to be consumed. In the example shown here, Service B consumes the event that was sent by Service A. Service B understands the formatting of the event and how to act on the event. Service B might also know that the event was sent by Service A, but it is not directly coupled to Service A. It is possible to implement the product ordering flow using choreography. Each service would send an event to indicate readiness for the next step in the process. The out-of-stock decision points could be implemented by specific services, deciding whether to send the in-stock or out-of-stock events. stock events. However, an enterprise order system requires visibility, error handling, and retries. Implementing these features in an event-based solution can be difficult. How would you troubleshoot issues with an event-based system? What happens if the process somehow aborts between locking the inventory in the database and updating the inventory in order? How do you make sure that requests

## [video_transcript] Video xX-zP8FxDqg
Source: https://www.youtube.com/watch?v=xX-zP8FxDqg
Time: 105.77-194.83s | https://www.youtube.com/watch?v=xX-zP8FxDqg&t=105s
ID: `2d109f95f1510db5` | Provenance: `whisper_hq`

are successfully sent to suppliers? With orchestration, each workflow execution is tracked separately the ordering process logic which may be built using many services or functions is defined in a single location retries and error handling can provide a reliable order handling flow sometimes your architecture requires decentralized control which cannot be provided by a single orchestrated workflow with orchestration if these services are built and managed by different teams or organizations shared management of the central orchestration process can be difficult. Choreography provides decentralized control, where each of the services or applications connects to the others using events. Each service can be separately managed by a different team or organization. Orchestration is a strong pattern when you want to control a complex process that you can manage centrally. Choreography is more appropriate when combining separate, decentralized services and applications using events, or when you want to leverage events from Google Cloud Services. You may find that using workflows and orchestration provides a visibility, air handling, and reliability required to create your complex services. You can use Event Arc to send events between the services. In the example shown here, the order, fulfillment, and marketing services are implemented using workflows. Event triggers between the services and the detection of new order files being uploaded into a cloud storage bucket are implemented using Event Arc.

