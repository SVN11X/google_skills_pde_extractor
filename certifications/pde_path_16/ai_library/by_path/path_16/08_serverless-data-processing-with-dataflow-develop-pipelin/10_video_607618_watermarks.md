# Watermarks

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607618` (kind: `video`, order: 10)
- Chunks: 6 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607618, https://www.youtube.com/watch?v=bYNTyTPjOk4

## [page] Windows, Watermarks, and Triggers - Watermarks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607618
ID: `26b07f8ed4bfb478` | Provenance: `extracted_page`

# Windows, Watermarks, and Triggers - Watermarks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607618

Previous

Mark as completed
Next

## [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 0.48-114.6s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=0s
ID: `f8a55c015d4dc88f` | Provenance: `whisper_hq`

With Windows, you decide where you put the message. But you now need to make another additional decision. When is the window going to emit the results? At the first glance, you may decide just to emit the results when the window closes. This is very intuitive if you have fixed windows. But in other situations, like session windows, it might not be so obvious. In addition to this, you will also receive late data, so you need to decide how to trigger output in the case of late data. But how is late data defined? If you are windowing by event time, your messages will be within the boundaries of the window. How do you decide if a message is late? Or that you have waited long enough for late data? This is where the concept of a watermark becomes useful. Let's focus on how windows work when there is no latency and no late data. In an ideal world, if there were no latency and everything was instantaneous, then these fixed time windows would just flash at the close of the window. At the very microsecond that the time H2 begins, a one-minute window terminates and flashes all the data. But this is only if there is no latency. But in the real world, in streaming pipelines, the order of our data will be altered. Even if you receive data in perfect order when it is processed in the pipeline in a distributed system, different messages will take different processing times, and that order will be lost. How can you decide that the window can be closed if the data is out of order? How can you be sure that no further and ordered messages will be received? In streaming pipelines, there are two dimensions of time. The relationship between the two defines what is called the watermark. The watermark is the relationship between the

## [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 114.6-235.16s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=114s
ID: `d269755b0306261d` | Provenance: `whisper_hq`

processing timestamp and the event timestamp. The processing timestamp is the moment the message arrives at the pipeline. Ideally, both should be the same with no delays. However, this rarely happens. There are always delays, latencies and so on. Any message that arrives before the watermark is said to be early. This happens too. If it arrives right after at the watermark, it's said to be on time. And if it arrives later, then it is late data. So the watermark is what defines whether a message is early or late. The watermark cannot be calculated because it depends on messages we have not yet seen. So Dataflow estimates the watermark as the oldest time stamp waiting to be processed. This estimation is continuously updated with every new message that is received. Now, why do you need to keep two dimensions of time and a watermark definition? Let's see how watermarks help decide when a window is complete and you can proceed with your calculations. In a real-world setting, data will always arrive with some lag time. This lag time is the difference between when the data was expected and when the data is actually arriving. This deviation from the ideal expectation is what we call the watermark. Data4 will keep track of the lag of every message, and will try to predict the value of the watermark lag in the future. When the timestamp of the last message is after or at the value of the watermark, then it means that the window can be considered complete. Any message received after this moment will be considered late. In this example, data 1 is late, because it is arriving much later than when it was expected. That is, it is arriving much later than the watermark. So data is only late when it is compared to the watermark. It doesn't make sense to talk about

## [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 235.16-346.22s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=235s
ID: `260aa2c16df7283c` | Provenance: `whisper_hq`

late data unless we have a watermark. DataFlow will wait until the watermark is trespass to close the window. It actually waits for some additional time, as a form of buffer. But after that, the window is flashed and the result is emitted. Any message coming after this moment will be considered late. You will need to make a decision about what to do with late data. The default behavior is to drop late data. But as you will see in the triggers section, you can choose to wait for late data and emit results again if there are any late messages. When you run a streaming pipeline in Dataflow, the job metrics page in Dataflow contains some details about the watermark values. The data freshness metric is actually related to the watermark of your input data. When you are processing fresh data, the data freshness metric value decreases when the window is closed, and those messages are considered now fully processed. Data has not waited until it starts being processed by Dataflow. In these situations, the watermark will be close to real time. Data freshness is the difference between real time and the timestamp of the oldest message waiting to be processed. The watermark is actually the timestamp of the oldest message that has not been processed yet. So data freshness is a measurement of how far the oldest message is far from the current moment. When you see a monotonically increasing value, it means that data has to wait at the input for more time, waiting to start to be processed. There could be two reasons for the additional wait. It could be because your pipeline is busy processing messages, or it could be because the input has increased very quickly and data is accumulating at the input, or it could be because of both. How can we distinguish between both situations?

## [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 346.22-458.24s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=346s
ID: `8c8f3e4b5266dca5` | Provenance: `whisper_hq`

For that, system latency is a useful metric. System latency measures the time it takes to fully process a message. This includes any waiting time in the input source. If for some reason the pipeline needs more time to process a message, then system latency will increase. For instance, because the pipeline is busy processing a complex message. When system latency keeps increasing and data freshness keeps increasing too, it means that the pipeline cannot process more messages until it does not finish processing the current messages. You are not necessarily receiving a lot of more messages. The pipeline is just taking longer to process the current messages. But if system latency remains constant or reduces, and does not monotonically increase, and data freshness value is monotonically increasing, that could be because there are many more messages at the input. For instance, we have received like a peak at the input. The pipeline keeps processing data at the same pace, so latency doesn't increase system latency, but unless Dataflow adds more workers to the pipeline, it will not be able to catch up with the input peak, and data freshness increases. If you are running without scaling, in this situation, Dataflow will spin up more workers to process this additional data received at the input. So although we don't get actual watermark values from Dataflow, with the freshness and latency metrics, we can reason about the situation of our pipeline, and diagnose if we are getting more input, or if the pipeline is busy doing more calculations. Dataflow itself uses these metrics to decide when to upscale or downscale, to adapt the amount of resource used to the actual demand of data processing. The ideal situation for a streaming pipeline is to have both stable data freshness and

## [video_transcript] Video bYNTyTPjOk4
Source: https://www.youtube.com/watch?v=bYNTyTPjOk4
Time: 458.24-557.58s | https://www.youtube.com/watch?v=bYNTyTPjOk4&t=458s
ID: `7c6af1b2ee0d1979` | Provenance: `whisper_hq`

system latency values. If data freshness monotonically increases and latency doesn't increase, that's evidence that you are receiving more input data. will spin up new workers because of the size of the backlog to be processed is increasing. If latency increases and data freshness is stable, then messages are taking more time in the pipeline to be processed. CPU usage will probably increase, so data flow will spin up new workers, but you may also see other situations that increase latency but no CPU usage. For instance, if you are accessing an external service or API and the service may be overloaded and taking a long time to respond. CPU usage will not be high, but the latency will increase. In that situation, autoscaling would not create more workers. They would be useless anyways to accelerate the pipeline in that situation. And if both metrics monotonically increase, then your backlog is increasing and your pipeline is also taking more time to process existing messages. Autoscaling should create more workers to adapt to the increasing demand. Thank you.

