# Google Cloud Observability

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685732` (kind: `video`, order: 47)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685732, https://www.youtube.com/watch?v=mGEE-TwVE1M

## [page] Monitoring and performance tuning - Google Cloud Observability | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685732
ID: `dd1d69de0afeaab3` | Provenance: `extracted_page`

# Monitoring and performance tuning - Google Cloud Observability | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685732

Previous

Mark as completed
Next

## [video_transcript] Video mGEE-TwVE1M
Source: https://www.youtube.com/watch?v=mGEE-TwVE1M
Time: 0.18-113.34s | https://www.youtube.com/watch?v=mGEE-TwVE1M&t=0s
ID: `a9c66c8af7fda1e1` | Provenance: `whisper_hq`

We start by looking at the components of Google Cloud Observability. The integrated managed services in Google Cloud Observability help you manage your running services and applications. Cloud monitoring provides visibility into the performance, availability, and overall health of cloud applications. You can collect metrics, events, and metadata from Google Cloud services and applications, and create alerting policies to provide timely the awareness of problems in your applications. Cloud Logging is a fully managed service that ingests application and platform log data, as well as custom log data from GKE environments, VMs, and other services inside and outside of Google Cloud. Cloud Logging lets you search and filter your logs and provides you the ability to troubleshoot and analyze log data for your applications. Error reporting counts, analyzes, and aggregates errors produced in your running cloud services. You add the error reporting library to your application and then report an error when it occurs. The error reporting dashboard displays a summary of each error found and the number of occurrences of each error, and notifications can be sent when a new or resolved error occurs. Cloud Trace is a distributed tracing system for Google Cloud that collects latency data from applications and displays it in near real time in the Google Cloud Console. Cloud Trace helps you understand how long it takes your application to handle incoming requests and analyze latency across services in the application. Cloud Profiler uses statistical techniques and low impact instrumentation that runs across all production application instances to provide a complete picture of an application's performance without slowing it down. Cloud Profiler helps you identify and eliminate

## [video_transcript] Video mGEE-TwVE1M
Source: https://www.youtube.com/watch?v=mGEE-TwVE1M
Time: 113.34-224.56s | https://www.youtube.com/watch?v=mGEE-TwVE1M&t=113s
ID: `5a56ffe575862494` | Provenance: `whisper_hq`

potential performance issues. Cloud Monitoring helps increase reliability by giving users the ability to monitor Google Cloud and multi-cloud environments to identify trends and prevent issues. With Cloud Monitoring, you can reduce monitoring overhead and improve your signal-to-noise ratio, letting you detect and fix problems faster. Why should application developers care about monitoring their applications? Monitoring is the foundation of application reliability. With Cloud Monitoring, you can build custom dashboards and use out-of-the-box dashboards to answer basic questions about your application. You can monitor your apps and infrastructure, whether they are running in Google Cloud, on-premises, or in other clouds. These dashboards let you monitor the health of your infrastructure and applications and easily spot anomalies. Monitoring over time also lets you see trends in application usage patterns. How large is my database and how fast is it growing? How quickly is my daily active user count growing? Which features of my application are used the most? Monitoring also can tell you what needs urgent attention. Is the application broken or will it soon break? Alerting on metric trends or limits lets you be notified of issues and fix them before they cause catastrophic failures. Monitoring can also be useful for for conducting retrospective analysis. The latency of our application increased dramatically overnight. What else happened around the same time? Is there a condition that I can alert on to let me fix the issue before it affects users? At a minimum, there are some key metrics that you should capture for your applications. You should create application dashboards that include the four golden signals, latency, traffic, errors, and saturation.

## [video_transcript] Video mGEE-TwVE1M
Source: https://www.youtube.com/watch?v=mGEE-TwVE1M
Time: 224.56-310.94s | https://www.youtube.com/watch?v=mGEE-TwVE1M&t=224s
ID: `319cb7fdef3b47d1` | Provenance: `whisper_hq`

Latency is the amount of time it takes to serve a request. Make sure to distinguish between the latency of successful and unsuccessful requests. For example, an HTTP error that occurs due to a loss of connection to a database or other backend service might be solved really quickly. However, because an HTTP 500 error indicates a failed request, including 500 errors in your overall latency might result in misleading metrics. Traffic is a measure of how much demand is placed on your system. It's measured as a system-specific metric. For example, web server traffic is measured as the number of HTTP or HTTPS requests per second. Traffic to a NoSQL database is measured as the number of read or write operations per second. Errors indicate the number of failed requests. Criteria for failure might be anything, like an explicit error, such as an HTTP 500 error, or a successful HTTP 200 response, but with incorrect content. It might also be a policy error. For example, your application promises a response time of one second, but some requests take over a second. Saturation indicates how full your application is, or what resources are being stretched and reaching target capacity. Systems can degrade in performance before they achieve 100% utilization, so make sure to set utilization targets carefully.

