# Windows

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607617` (kind: `video`, order: 9)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607617, https://www.youtube.com/watch?v=BFpw6jqHq9A

## [page] Windows, Watermarks, and Triggers - Windows | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607617
ID: `65b535b5baddfe31` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Windows | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607617

Previous

Mark as completed
Next

## [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 0.69-113.79s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=0s
ID: `572da714b0fcf4d1` | Provenance: `whisper_hq`

Hi, it's me again, Israel Erraiz, a strategic cloud engineer at Google. In this video, you will learn about how to process data in streaming with Dataflow. For that, there are three main concepts that you need to learn. How to group data in Windows, the importance of watermarks to know when the window is ready to produce results, and how you can control when and how many times the window will emit output. Let's start talking about Windows. is likely that your first experience with data processing pipelines is processing data in batch. Batch pipelines are often run on some schedule, for instance once a day, so they produce fresh results with frequency. Running batch pipelines with a certain frequency is also a way to chunk data. So when we have large amounts of data, we can divide the processing and handle all the data by doing batches. In situations like this, what you probably need as a streaming pipeline. It is likely that your data is not stationary, despite being processed in batches. The batches are artificial splits to simplify the processing of data. If your data is not stationary, Apache Veeam lets you handle it as a string of continuous data. However, dealing with strings is not only a matter of continuity and making splits to process data. there are other inherent problems to processing data and streaming. One of the main problems you have to deal with when processing data and streaming is a lack of order. Imagine a situation where you are processing events coming from a mobile application. One of your users, here shown as a green square, started using the application at home at eight in the morning. You received some messages in your pipeline. Good. Then another user, shown here

## [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 113.79-233.41s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=113s
ID: `5db2ace55361fbc7` | Provenance: `whisper_hq`

as a yellow hexagon did the same but this user was riding the subway in a tunnel with no phone coverage. When the user returns to the surface and there is phone coverage, you get the message with some delay. But wait, it may be worse. Yet another user, the circle in blue here, was using your fantastic application while flying on a very long transcontinental flight using their mobile phone in airplane mode. This user enables the phone signal when they arrive at the destination and suddenly you start getting more messages that were produced at 8 in the morning, but that you are only seeing hours later. How can you deal with out of order data? And how can you make splits to process data? The answer to both is Windows. But But these windows are not just simple groups or batches of data, let's see why. So a window is just a way to divide data in groups, in order to do some transformations with the data. Windowing divides data into time-based finite chunks. Windows are required when doing aggregations over unbounded data using bin primitives, such as a group by key or combiners. However, you can also do aggregations using state and timers without having to use a window. In streaming pipelines, there are two dimensions of time, processing time and event time. In processing time, Dataflow assigns the current timestamp to every new message. In event time, we use instead the timestamp of the messages, as it was set in the original source when the message was produced. If you group messages by processing time, this is the same as micro-batching. Messages that were produced around the same time, if they arrive out of order, will be assigned to different batches. Processing time is fine depending on the kind of calculations you want to perform, but event

## [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 233.41-363.19s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=233s
ID: `54da1b4dfb992c65` | Provenance: `whisper_hq`

time enables you to apply a more complex aggregation logic to the data. In event time, messages are grouped together depending on their timestamps generated at the source, not depending on the moment of their arrival. For instance, one message may be late and arrive very closely to another on-time message. These two messages belong to different windows, but are arriving at approximately the same time. Dataflow reads the message's timestamps, determines that one of the messages was actually late and assigns it back to the proper window, assuming the window is still open or waiting for late data. By doing this, we can recover the order and groups of data as they were produced in the source, even if they arrive out of order to data flow. This is a very powerful feature of streaming pipelines, and herein lies the possibilities of doing complex and sophisticated calculations in streaming pipelines, even in the case of out-of-order delivery. Apache Bean includes three different types of windows that are available by default. Fixed, sliding, and sessions. We can also create custom window types. Fixed windows are those that are divided into tiny slices. For example, hourly, daily, monthly fixed time windows consist of consistent non-overlapping intervals. Sliding time windows also represent time intervals in the data stream. However, sliding time windows may overlap. For example, each window will make capture 60 seconds worth of data, but a new window will start every 30 seconds. The frequency with which sliding windows begin is called a period. A typical application of sliding windows would be to calculate a moving average. Session-based windows capture bursts of user activity. Session windows are defined by a minimum gap duration and the timing is triggered by another

## [video_transcript] Video BFpw6jqHq9A
Source: https://www.youtube.com/watch?v=BFpw6jqHq9A
Time: 363.19-377.31s | https://www.youtube.com/watch?v=BFpw6jqHq9A&t=363s
ID: `60f2cb62da09ec19` | Provenance: `whisper_hq`

element. Session windows are data-dependent windows. They are not known ahead of time. You need to look at the data to figure them out. Those are user sessions, user navigating on a website, etc.

