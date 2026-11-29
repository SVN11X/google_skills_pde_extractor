# Triggering functions

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `video_621684` (kind: `video`, order: 8)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/505/video/621684, https://www.youtube.com/watch?v=VMjHWjj9i5I

## [page] Calling and connecting Cloud Run functions - Triggering functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621684
ID: `1853ec3c3165d9f8` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Triggering functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621684

Previous

Mark as completed
Next

## [video_transcript] Video VMjHWjj9i5I
Source: https://www.youtube.com/watch?v=VMjHWjj9i5I
Time: 0.77-128.19s | https://www.youtube.com/watch?v=VMjHWjj9i5I&t=0s
ID: `79ca3dd6134d4082` | Provenance: `whisper_hq`

In this module, we'll discuss how you can call Cloud Run functions with function triggers. You will learn about the different types of function triggers and how to use them when deploying your functions. We will also discuss how to connect Cloud Run functions to virtual private cloud VPC networks within your cloud infrastructure. Finally, we will review connecting Cloud Run functions with workflows. We'll first discuss cloud-run functions triggers, then how to connect cloud-run functions with workflows, and how to connect cloud-run functions to resources in a VPC network. You can then put this in practice by completing an optional lab to connect cloud-run functions to resources in a VPC network. Finally, we'll review the topics that were discussed in this module. Let's get started with Cloud Run Functions triggers. You set up Cloud Run Functions to execute in response to various scenarios by specifying a trigger for your function. Triggers can be HTTPS requests or one of several supported cloud events. There are two categories of triggers. HTTP triggers, which react to HTTP requests and correspond to HTTP functions. And event triggers, which react to events within your Google Cloud project and correspond to event-driven functions. You specify triggers as part of function deployment. You can have the same event cause multiple functions to execute by deploying multiple functions with the same trigger source settings. But you cannot bind the same function to more than one trigger at a time. With event-driven Cloud Run functions, you can create EventARQ event triggers using filters. Event filters can include the service name, method name, event type, and other information. You can create triggers with the correct event filters in the Google Cloud Console or with

## [video_transcript] Video VMjHWjj9i5I
Source: https://www.youtube.com/watch?v=VMjHWjj9i5I
Time: 128.19-253.81s | https://www.youtube.com/watch?v=VMjHWjj9i5I&t=128s
ID: `e9840950bd3fcf78` | Provenance: `whisper_hq`

the G-Cloud CLI. All event-driven Cloud Run functions use EventARQ for event delivery. EventARQ supports more than 90 Google Cloud sources, including events from cloud audit logs, external SaaS event sources, and custom sources by publishing to PubSub. You can integrate Cloud Run functions with any other Google service that supports PubSub as an event bus, for example, Cloud Logging and Cloud Scheduler. This is possible because Cloud Run functions can be triggered by messages on a PubSub topic. You can also use HTTP Cloud Run functions as task handlers with Cloud Tasks. Using the Gmail Push Notification API, you can send Gmail events to a PubSub topic and consume them with Cloud Run functions. HTTP triggers enable a function to run in response to HTTPS requests. When you specify an HTTP trigger for a function, the function is assigned a URL at which it can receive requests. Run functions are assigned an HTTPS endpoint at which they can be invoked. HTTP triggers support the get, post, put, delete, and options request methods. PubSub triggers enable functions to be called in response to PubSub messages. When you specify a PubSub trigger for a function, you also specify a PubSub topic. Your function will be called whenever a message is published to the specified topic. For a function to use a PubSub trigger, it must be implemented as an event-driven function. If a Cloud event function is used, the PubSub event data is passed to the function in the Cloud events format. If a background function is used, the PubSub event data is passed to the function in the PubSub message format. In Cloud run functions, PubSub triggers are implemented as a type of event arc trigger. Cloud storage triggers enable functions to be called in response to changes in cloud storage.

## [video_transcript] Video VMjHWjj9i5I
Source: https://www.youtube.com/watch?v=VMjHWjj9i5I
Time: 254.81-374.69s | https://www.youtube.com/watch?v=VMjHWjj9i5I&t=254s
ID: `ac5495da1c732755` | Provenance: `whisper_hq`

When you specify a cloud storage trigger for a function, you choose an event type and provide a specific cloud storage bucket. The function will be called whenever a change occurs on an object or file within the specified bucket. For a function to use a cloud storage trigger, it must be implemented as an event-driven function. If a cloud event function is used, the cloud storage event data is passed to the function in the cloud events format. If a background function is used, the cloud storage event data is passed to the function in the storage object data format. In Cloud Run functions, cloud storage triggers are implemented as a type of event arc trigger. Firestore triggers enable functions to handle events in Firestore that is in the same Google Cloud project as the function. When you specify a Firestore trigger for a function, you choose an event type and a document path. When an event of the specified type occurs on a document, the function is invoked. Firestore supports create, update, delete, and write events. The function receives a data object with a snapshot of the affected document. Firestore triggers only apply at the document level. It is not possible to create a trigger for a specific document field or collection. Firestore must be in the same Google Cloud project as the function. The function can be a cloud event or background function based on the language runtime. Cloud Run functions supports triggers for various Firebase services. Google Analytics for Firebase, Firebase Cloud Run Functions First Generation Only, Firebase Realtime Database, Firebase Authentication for Cloud Run Functions First Generation Only, and Firebase Remote Config. You can handle events in the Firebase service that is in the same Google Cloud project as the function.

