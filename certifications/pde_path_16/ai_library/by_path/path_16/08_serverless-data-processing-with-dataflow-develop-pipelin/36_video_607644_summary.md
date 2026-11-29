# Summary

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607644` (kind: `video`, order: 36)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607644, https://www.youtube.com/watch?v=QYjocoiVpIQ

## [page] State and Timers - Summary | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607644
ID: `62cdf8bbc280c1da` | Provenance: `extracted_page`

# State and Timers - Summary | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607644

Previous

Mark as completed
Next

## [video_transcript] Video QYjocoiVpIQ
Source: https://www.youtube.com/watch?v=QYjocoiVpIQ
Time: 0.0-124.66s | https://www.youtube.com/watch?v=QYjocoiVpIQ&t=0s
ID: `0cd7a693b5bb6850` | Provenance: `whisper_hq`

In the previous videos, you have learned about how you can use state and timers to implement stateful transformations. Remember, there are two types of timers available in Apache Bean. ProcessingTimeTimers are good for implementing timeouts. And EventTimeTimers are good for output based on data completeness. The time in ProcessingTime is relative to the previous messages. And you will have periodic outputs based on that relative time. Event timers are based on the timestamps of the messages being processed. If you want to make sure that you are emitting output when data is complete and you don't expect more data, then use event timers. A word of warning with event timers. Always make sure to clear the state after emitting the output. If you leave the state behind, the do function will keep waiting for new data and that will consume resources in your pipeline. In summary, for short and predictable latencies with maybe incomplete results, use processing time. For complete outputs, with possible high latency, use event timers. Depending on the kind of state that you want to accumulate, you can use a different type of state variables. Value state is generic. It can hold any kind of value of any type. If you want to add several elements, use a back state for a more efficient pipeline. A back will return the objects that were added previously but with no guarantee of order. Appending objects to a back is very fast. For any kind of aggregation that is associative and commutative, it is better to use the combining state. And, if you are going to maintain a set of key values, a dictionary, a map, use mapState. With a map, you have random access given a key. MapState is more efficient than other state variables for retrieving specific keys. Finally, the setState.

## [video_transcript] Video QYjocoiVpIQ
Source: https://www.youtube.com/watch?v=QYjocoiVpIQ
Time: 124.66-207.03s | https://www.youtube.com/watch?v=QYjocoiVpIQ&t=124s
ID: `d746a4062a1e4edb` | Provenance: `whisper_hq`

Available in the Apache Beam programming model, but not supported in Dataflow. You may use the backState for similar purposes instead. In summary, state and timers open a lot of new possibilities for your due functions. You could implement domain-specific triggering of results, not only based on time, but based on anything you may think of. There are also applications for slowly changing dimensions, when you keep a dimension table and only a reference to every dimension in a large collection of data. How do you update your large collection of data when the dimension changes? Yes, with state and timers. Coins in streaming or joining all the elements of a graph with all the elements of another graph . You can also apply state and timers to implement such a join logic. In any situation where you need fine control on how the aggregation of the elements is done, state and timers allow you to implement precise and complex logic. In general, any workflow that should be applied per key can be expressed as state and timers. State and timers are a very powerful feature of Apache Beam. You can implement the complex logic in the do function and do much more than just map and filters. We could almost say that the limit of the different things you can do with state and And timers is imagination.

