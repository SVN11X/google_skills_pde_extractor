# Timer API

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607643` (kind: `video`, order: 35)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607643, https://www.youtube.com/watch?v=C6arToRWCzM

## [page] State and Timers - Timer API | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607643
ID: `4c723e4c76d7f70f` | Provenance: `extracted_page`

# State and Timers - Timer API | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607643

Previous

Mark as completed
Next

## [video_transcript] Video C6arToRWCzM
Source: https://www.youtube.com/watch?v=C6arToRWCzM
Time: 0.0-118.6s | https://www.youtube.com/watch?v=C6arToRWCzM&t=0s
ID: `1554a2e8706a5481` | Provenance: `whisper_hq`

In addition to the state API, you can also use timers in your stateful transformations. The combination of both state and timers enables you to create rich and complex stateful transformations. Let's see how state and timers work together. Timers are used in combination with state variables to ensure that the state is clear at regular intervals of time. As with the case of windows and triggers, we can define timers either in event time or processing time. Event time timers depend on the watermark value. Processing time timers depend on the clock of the workers and not on any timestamp included in the messages that are being processed. With a timer we can solve the problem of state being kept indefinitely. When the do function is processing the last messages of the last bundle, It is likely that the last buffer will not reach the threshold value set in the code. Also, if messages are coming slowly, it may take a long time for the buffer to fill up. In both situations, you probably will want to produce some results, rather than wait for a long time until more messages show up. Timers are useful for that. Let's revisit our example, but now let's add a timer to avoid having the state wait indefinitely. This example is in Python. The logic for the state is the same as in the previous examples. But now the do function has also an event time timer. When the watermark trespasses the value of allowed lateness, the timer expires. Then the state will be processed and clear even if the buffer has not reached the limit size yet. By using a timer, you ensure that your state is not kept indefinitely and that the do function will finish even if no new messages are coming.

## [video_transcript] Video C6arToRWCzM
Source: https://www.youtube.com/watch?v=C6arToRWCzM
Time: 118.6-230.32s | https://www.youtube.com/watch?v=C6arToRWCzM&t=118s
ID: `19a3217d1d323680` | Provenance: `whisper_hq`

Without the timer, the do function would have to be waiting indefinitely until the size of the buffer reaches the limit. Note that you need to add an expiring method and annotate it with onTimer. This is the method that is called when the timer expires. This is the same example but in Java. You need to use the timerId annotation to create the timer and the onTimer annotation for the method that is called when the timer expires. The logic is the same as in the Python example. The timerExpiring method ensures that the bundles are processed even if the count does not reach the minimum count size, or if the messages are coming in very slowly. In summary, this is the do function implemented in the examples. In addition to the two state variables, the do function has now a timer, which is called when the watermark goes over a certain value of allowed lateness. This is the typical pattern combining state variables and timers. Remember that you have two options for timers, event time and processing time. You should use event time timers when you want to do the callback based on the watermark and the timestamps of your data, that is, when data is stale. Event time timers will be influenced by the rate of progress of the input data. Processing time timers will expire regardless of the progress of your data. The timer will trigger at regular intervals. Either event or processing time timers can be used for the example shown in the previous slides. You need to decide whether you want to fire always at regular intervals or depending on the pace of progress of your data and use the timers accordingly.

