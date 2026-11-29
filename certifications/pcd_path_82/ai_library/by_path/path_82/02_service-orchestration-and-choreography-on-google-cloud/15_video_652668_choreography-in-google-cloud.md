# Choreography in Google Cloud

- Module: Service Orchestration and Choreography on Google Cloud (`course_templates_465`)
- Submodule: `video_652668` (kind: `video`, order: 15)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/465/video/652668, https://www.youtube.com/watch?v=YwHUxFJTaoI

## [page] Choreography and Orchestration - Choreography in Google Cloud | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/465/video/652668
ID: `e89b2247318feee6` | Provenance: `extracted_page`

# Choreography and Orchestration - Choreography in Google Cloud | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/465/video/652668

Previous

Mark as completed
Next

## [video_transcript] Video YwHUxFJTaoI
Source: https://www.youtube.com/watch?v=YwHUxFJTaoI
Time: 0.08-114.08s | https://www.youtube.com/watch?v=YwHUxFJTaoI&t=0s
ID: `3fa9bb3523621ab6` | Provenance: `whisper_hq`

now that you understand the basics of service choreography and orchestration we will discuss how you can choreograph services in google cloud pubsub is one of the services on google cloud that can be used to choreograph services pubsub is a fully managed real-time messaging service that lets you send and receive messages between independent services or applications a publisher sends a message to a pubsub topic this publisher is often a custom built application but it could also be a google service the message is stored within pubsub and then delivered to the message queue for each subscriber for the topic each pubsub subscriber then receives the message a subscriber with a pull subscription would occasionally pull for messages that have been sent to the topic a push subscription would cause the message to be automatically sent to a configured endpoint for the subscription the subscriber would then acknowledge the message. Acknowledging a message removes it from the queue. The deletion of the queued message follows handling of the message, which guarantees that a message will be handled at least once. Here is an example of using PubSub to connect services and build an application. This diagram shows an image resizing application. A PubSub topic is created for image uploads. A specific cloud storage bucket is configured to send a PubSub message to that topic when a new image is received. When the mobile device application uploads a new image to the image uploads bucket, a PubSub message is automatically sent to PubSub. This message is then forwarded to the two subscribers, the resizing service and the upload confirm application. The upload confirm application updates Firestore, storing the fact that the image upload completed successfully.

## [video_transcript] Video YwHUxFJTaoI
Source: https://www.youtube.com/watch?v=YwHUxFJTaoI
Time: 114.08-231.44s | https://www.youtube.com/watch?v=YwHUxFJTaoI&t=114s
ID: `69dc4d3c15f83882` | Provenance: `whisper_hq`

The resizing service resizes the image, storing it in the resized image bucket, and also updating Firestore with the status. The application can track status updates in Firestore using Firebase real-time database updates. Each of the Cloud Run services can remain fairly simple, with PubSub initiating processing when there's an image to act upon. Event Arc is Google Cloud's fully managed eventing system that makes building event-driven applications easy. EventArc supports many Google Cloud products as event sources. For some Google Cloud services, the source can directly send events to EventArc. For Google services or event types that do not support direct access, EventArc can seamlessly use Cloud Audit Logs entries to generate events. Third-party providers can also utilize the EventArc API to create events. don't need to write code to parse audit logs or poll for events. PubSub messages to specified topics may also be used as event sources. This integration allows custom applications to send events. An event trigger is a rule-based filter to route specific event types from a particular event source to specified event consumers or targets. EventArc uses PubSub as its transport layer due to its superior reliability and observability. EventArc automatically creates and manages PubSub topics and subscriptions to facilitate event delivery. Your applications only need to accept HTTP requests that are automatically sent by EventArc. Applications do not need to use PubSub directly. Events are delivered to targets using the standard CNCF cloud events format, regardless of event source. Whenever you create a trigger, you can see the format and fields that will be used for that specific event.

## [video_transcript] Video YwHUxFJTaoI
Source: https://www.youtube.com/watch?v=YwHUxFJTaoI
Time: 231.44-324.12s | https://www.youtube.com/watch?v=YwHUxFJTaoI&t=231s
ID: `f2941812ea3366a6` | Provenance: `whisper_hq`

The Cloud Events format used by Event Arc specifies a common metadata format for describing event data, providing interoperability across services, platforms, and systems. Publishers of events historically tended to use their own formats for their events. By standardizing on a specific format, Cloud Events allows developers to use the same event handling logic in their code, regardless of the source or type of the event. Cloud Events provides SDKs for many of the common programming languages in use today, like Python, JavaScript, Java, Go, C Sharp, Ruby, and PHP. Developers can use these SDKs to easily parse incoming events, increasing code portability and developer productivity. EventArc is an abstraction layer on top of PubSub that provides some significant benefits when designing an event-driven application. EventArc can use many built-in services as a source for events. EventArc makes it easy to detect changes within many Google Cloud services and third-party applications and automatically trigger code to run in response to those changes. EventArc provides a simple rule-based interface to select the source, filter, and destination of a trigger. With PubSub, you must write code to ingest events and manage topics and subscriptions. Finally, you should use EventArc when you want a standardized event format. By using the standard Cloud Events format, you can use Cloud Event SDKs to create and consume events.

