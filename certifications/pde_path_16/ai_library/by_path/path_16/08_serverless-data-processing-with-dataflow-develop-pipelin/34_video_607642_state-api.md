# State API

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607642` (kind: `video`, order: 34)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607642, https://www.youtube.com/watch?v=7q7TW-JLpf8

## [page] State and Timers - State API | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607642
ID: `3b102db85410999d` | Provenance: `extracted_page`

# State and Timers - State API | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607642

Previous

Mark as completed
Next

## [video_transcript] Video 7q7TW-JLpf8
Source: https://www.youtube.com/watch?v=7q7TW-JLpf8
Time: 0.53-120.05s | https://www.youtube.com/watch?v=7q7TW-JLpf8&t=0s
ID: `25781af30f76438c` | Provenance: `whisper_hq`

Hello, my name is Israel Reiz and I work as a strategic cloud engineer at Google. In this video you will learn about state and timers, two powerful features that you can use in your do function to implement stateful transformations. Let's start learning about the state API. Apache Beam pipelines can aggregate data with two main types of transforms, using group by key or combined. 9. Pardus cannot do aggregations. This is because normally Pardus is a stateless transform. You can map from 1 to 0, 1 to 1, or 1 to many elements, but you cannot aggregate them together. Or can you? For instance, if you want to count the number of messages you have seen per key, is it possible to do that with a Pardu? Apache Bing comes with additional possibilities for Pardus, stateful transformations. You can have state variables that can be reused across elements to do any kind of calculation that requires accumulating state from several different messages. With stateful Pardus, there are many aggregations that can be implemented without having to use a combiner or a group by key. State is maintained per key, so the input should be pairs of key values. For streaming pipelines, the state is also maintained per window. The state can be read and mutated during the processing of each one of the elements. The state is local to each one of the transforms. For instance, two different keys processed in two different workers are not able to share a common state, but all elements in the same key can share a common state. In this Pardue, we are receiving squares and we are doing an element by element transform to circles. We are also calculating the total area of the squares seen so far. To do this calculation, we are accumulating the partial results in a state variable.

## [video_transcript] Video 7q7TW-JLpf8
Source: https://www.youtube.com/watch?v=7q7TW-JLpf8
Time: 120.05-244.17s | https://www.youtube.com/watch?v=7q7TW-JLpf8&t=120s
ID: `1a8860e6ea05faed` | Provenance: `whisper_hq`

The state variables are parsed to the process element as any other variable, and can be safely mutated from within the process element method. You might be wondering that if you create your undo function class, why not using class members as state variables? In case of reprocessing, for instance, because of errors, Dataflow takes care of making sure that the mutation of the state is consistent and safe. It will discount any mutation that has not been fully processed. If you use normal class members for keeping that state, you would have to implement that logic to discount that and ensure that your state mutation is safe and consistent. And that's actually very complex. Finally, in step 3, after reaching the limit, the state value is read and we produce an output using the accumulated state value . We could have just produced the state value as output, but in general, we can produce any output that requires that value. In this example, the pipeline is calling an external service to enrich the data that is being processed. If you are running a large pipeline in Dataflow, accessing an external service for every element that you're processing in a part two can be problematic. You will be making millions of calls per second from hundreds of different workers. It is very easy to overwhelm an external service in that situation. How can you overcome this problem? The state variables allow you to batch the request by accumulating elements in a buffer and making batch calls to the external services. Thus, for example, you can make a call every 10 messages. Let's see the code for this example. This example is in Python. There are two state variables, buffer state and count state. These are passed to the process method of your do function as additional input arguments.

## [video_transcript] Video 7q7TW-JLpf8
Source: https://www.youtube.com/watch?v=7q7TW-JLpf8
Time: 245.49-320.18s | https://www.youtube.com/watch?v=7q7TW-JLpf8&t=245s
ID: `35c4596cd7f9ab22` | Provenance: `whisper_hq`

In the buffer state, the do function is adding new elements. Right after, the do function increases the count. When the count surpasses the max buffer size, the call to the external service is made. In this example, we have omitted this call for simplicity. It is important to remember to clear the state once it has been used. The do function will not finish entirely unless the whole state has been cleared. This is the same example, but in Java. In Java, you need to annotate the state variables using a state ID. And they are also passed as additional input arguments to the process method of the do function. Again, we have omitted the actual call to the external service for the purpose of simplicity. Now, both this code and the Python version shown in the previous slide have a problem. For the last message that we receive or for the last messages that we receive, What if the buffer does not reach this max buffer size? The do function would keep that state indefinitely, and the do function would never finish. How can you solve that problem? Let's introduce the concept of timers.

