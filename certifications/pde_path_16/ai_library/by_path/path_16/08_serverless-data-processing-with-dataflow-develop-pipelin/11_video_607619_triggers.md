# Triggers

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607619` (kind: `video`, order: 11)
- Chunks: 6 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607619, https://www.youtube.com/watch?v=D4eU4HdIzgs

## [page] Windows, Watermarks, and Triggers - Triggers | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607619
ID: `6d86619cdb982c5e` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Triggers | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607619

Previous

Mark as completed
Next

## [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 0.24-112.56s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=0s
ID: `5628cbd32321ebe6` | Provenance: `whisper_hq`

You have seen how the watermark is useful to have an idea of data completeness and how to use metrics to see how the watermark is evolving. The default behavior is to trigger results when the watermark is passed, but that can be often a very long time. Do you have to wait that long before you can see results coming out of your windows? No, you don't. Triggers are useful to define in precise detail when we want to see the results of our window. let's see how triggers work by using triggers you can control the latency to produce a result or you can ensure the data completeness before you emit a result or a combination of both triggers can be based on event time for instance emit results after 30 seconds as measured by the messages and stamps or on processing time for instance emit results every 30 seconds as measured by the worker's clock, regardless of the messages and stamps. And they can also be based on data. For instance, emit some results after seeing 25 messages. Or you can use any combination of the above triggers. With a composite trigger, we can implement a very complex logic for deciding when and how many times to trigger the results of our windows. The default behavior is to trigger at the watermark. So if you don't specify a trigger, you are actually using the trigger after watermark. After watermark is an event time trigger. We could also apply any other trigger using event time. The messages time stamps are used to measure time with these triggers. But we could also add custom triggers. If the trigger is based on processing time, the actual clock real time is used to decide when to emit the results. For instance, you could decide to emit exactly every 30 seconds, regardless of the timestamps of the messages

## [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 112.56-226.36s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=112s
ID: `06d96219bb7ec5e7` | Provenance: `whisper_hq`

that have arrived to the window. After count is an example of a data-driven trigger. Rather than emitting results based on time, here we trigger based on the amount of data that has arrived within the window. The combination of several types of triggers opens a world of possibilities with streaming pipelines. We may emit some results early, using after processing time, and then again at the watermark when data is complete, and then for the next five messages that arrive late after the watermark. In summary, you can use triggers to make sure that you emit results early, which is to say with minimal latency. Or you can use them to make sure that you process late data and that your results include all the relevant messages, even if those messages are delayed. Or you can combine the two conditions. For instance, make sure that you emit results early and later repeat the calculation and emit new results when data is complete. But when you emit results several times, how does Apache Beam repeat the calculation? You can actually control that. Let's talk about accumulation modes. When you trigger the window several times, you have to decide on the desired accumulation mode. There are two accumulation modes in Apache Beam. Accumulate and discard. With accumulate, every time you trigger a gain in the same window, the calculation is just repeated, with all the messages that have been included in the window so far. With discard, once some messages have been used for a calculation, those messages are discarded. If new messages arrive later and there is a new trigger, the result will only include the new messages. those messages will be discarded again, should there be any additional trigger later. Let's see how these modes work with an example.

## [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 226.36-349.82s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=226s
ID: `4e72377aaa136ae7` | Provenance: `whisper_hq`

This example is using fixed windows of 10 minutes, but you don't want to wait so long until you see results, so the trigger is set to event timed every couple of minutes. In the first trigger, the window has only seen 2 messages, and we emit the list containing just 2 messages. By the time the next trigger fires up, the window has received 4 more messages. Now the trigger emits the list again containing the previous messages and the new messages. The third trigger again includes all the previous messages and the new messages. If your window is very wide, using accumulate as the accumulation mode may consume considerable resources, as the accumulated output has to be stored while the window is still open. The windows and the messages here are the same as in the previous slide, but now we have set the accumulation mode to discard. Every new trigger will only use the new messages that the window has received so far, and once the result is emitted, it will discard those messages. If the calculation you need to make with your windows is associative and commutative, you can safely update that calculation using discard mode without any loss of accuracy. In the output storage where you store the partial results, you should be able to aggregate the partial results to get the actual calculation value. The main advantage of using the discard mode is that the performance will not suffer even if you use a very wide window because no state, no accumulation is stored for very long, only until the next trigger is released. Let's see how to specify triggers in Apache Bean. These examples here are in Python. In the example at the top, the pipeline triggers more than once per window. There will be a trigger 30 seconds after opening the window. And then again once the watermark is reached.

## [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 349.82-467.07s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=349s
ID: `dfe3b0ef3eb6bba3` | Provenance: `whisper_hq`

After that, for every late message within the first two days, there will be an additional trigger. So every window will produce more than one output. Bear that in mind when designing your trigger. In the example at the bottom, the window is not triggered at the watermark, but whenever the window sees 100 messages, or 60 seconds have passed, whichever happens first. The trigger only computes the deltas. Once a trigger is calculated, the previous messages are discarded. Because the window allows for two days to wait for late data, the trigger will produce output if we have late messages within two days after the watermark. So even if we are not triggering at the watermark, the watermark is still important. You may have heard, by the way, that the Python SDK of Apache Bean doesn't support setting a value for allowed lateness. That was the case some time ago. But now allowed lateness is fully supported in Python, in Dataflow and other runners. These are the same examples, but in Java. Here you need to specify the type of the P collection. We are assuming it's a string, but it could be actually any other type, even a custom class. The API is different than in the case of Python, more adapted to the customs of Java. But the concepts are exactly the same as those shown in the previous slide. You have learned how to process data in streaming with Apache Beam. Streaming is not only about the continuity of data. It has other important features as well. The most prominent, lack of order when receiving data. Windows can help with that. Window by event time lets you recover the natural order of the data. But you can also use processing time, which is more like micro-batching. To emit results in a window, watermarks are important to know if our data is complete

## [video_transcript] Video D4eU4HdIzgs
Source: https://www.youtube.com/watch?v=D4eU4HdIzgs
Time: 467.07-489.65s | https://www.youtube.com/watch?v=D4eU4HdIzgs&t=467s
ID: `2df2a9e9aeb6f0ed` | Provenance: `whisper_hq`

or whether we should still wait for more data. If data arise after the watermark, that data will be considered late. That's not a big deal. With triggers, we can decide how to deal with late data. Remember that custom triggers let you decide when to meet results, early when the data is complete and so on. And the window may have several triggers.

