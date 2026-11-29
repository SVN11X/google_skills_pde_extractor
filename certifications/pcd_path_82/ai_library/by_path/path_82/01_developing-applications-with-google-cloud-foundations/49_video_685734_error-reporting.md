# Error Reporting

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685734` (kind: `video`, order: 49)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685734, https://www.youtube.com/watch?v=SBwL8pCgDHM

## [page] Monitoring and performance tuning - Error Reporting | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685734
ID: `58895ae02bf40919` | Provenance: `extracted_page`

# Monitoring and performance tuning - Error Reporting | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685734

Previous

Mark as completed
Next

## [video_transcript] Video SBwL8pCgDHM
Source: https://www.youtube.com/watch?v=SBwL8pCgDHM
Time: 0.32-115.0s | https://www.youtube.com/watch?v=SBwL8pCgDHM&t=0s
ID: `2a3f8ba04f822c8a` | Provenance: `whisper_hq`

Error reporting notifies you of errors in your application and helps you investigate the cause. Error reporting counts, analyzes, and aggregates the crashes in your running cloud services. A centralized error management interface provides sorting and filtering capabilities and shows error details such as timing, occurrences, first and last seen dates, and number of affected users. You can opt-in to receive email and mobile alerts when new errors are found. Application error events are processed and displayed in the interface within seconds. Errors are either reported by the Error Reporting API, or inferred to be errors when Error Reporting inspects log entries for common text patterns such as stack traces. Error events are intelligently grouped into error groups and deduplicated by analyzing stack traces, helping you understand the different errors you're encountering, regardless of the number of occurrences. You can see your application's top or new errors in a clear dashboard. Stack traces are parsed and displayed in a way that helps you focus on what matters. The stack trace for an error event is displayed along with a list of occurrences within the error group, so it's easy to investigate similar error events at the same time. Gemini Cloud Assist can help you debug and resolve Google Cloud errors through in-console explanations, conversational debugging, and deployment and infrastructure diagnostics. You might need to enable error reporting, depending on where your service is running. Error reporting is automatically enabled for Cloud Run services and functions. You can enable error reporting on Google Kubernetes Engine by adding the Cloud Platform Access Scope when you create the cluster. Apps running on Compute Engine will report error events

## [video_transcript] Video SBwL8pCgDHM
Source: https://www.youtube.com/watch?v=SBwL8pCgDHM
Time: 115.0-215.75s | https://www.youtube.com/watch?v=SBwL8pCgDHM&t=115s
ID: `830887ef09f29514` | Provenance: `whisper_hq`

by granting the VM service account the error reporting writer role. Error reporting can be used in many popular languages, including Go, Java, Node.js, PHP, Python, Ruby, or .NET. You can use client libraries, the REST API, or send errors with cloud logging. Here's an example of using the client library to report errors in a node.js app. After including the error reporting library, you just need to create a client and a new error event, add the details to the error event, and then report the error. The error event is reported asynchronously so that your code can continue processing without waiting for delivery of the error event. To see your errors, open the error reporting page in the Google Cloud Console. By default, error reporting shows you a list recently occurring open and acknowledged errors in order of frequency. Errors are grouped and deduplicated by analyzing their stack traces. Error reporting recognizes the common frameworks used for your language and groups errors accordingly. You can sort errors based on number of occurrences or by first and last seen. You can also link an issue tracker link to an an error group. Selecting an error entry opens an error details page. On this page, you can examine information about the error group, including the number of occurrences over time, specific error events, and stack traces. To view the log entry associated with a sample error, click View Logs from any entry in the Recent Samples panel and you will be taken to Logs Explorer.

