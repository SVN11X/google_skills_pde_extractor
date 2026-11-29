# DoFn Lifecycle

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607612` (kind: `video`, order: 4)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607612, https://www.youtube.com/watch?v=juDY2t6cKRA

## [page] Beam Concepts Review - DoFn Lifecycle | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607612
ID: `c2b4c00087f74d1c` | Provenance: `extracted_page`

# Beam Concepts Review - DoFn Lifecycle | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607612

Previous

Mark as completed
Next

## [video_transcript] Video juDY2t6cKRA
Source: https://www.youtube.com/watch?v=juDY2t6cKRA
Time: 0.0-125.46s | https://www.youtube.com/watch?v=juDY2t6cKRA&t=0s
ID: `90bf9512d20b263d` | Provenance: `whisper_hq`

One of the main features of Apache Bean is the richness of possibilities that you can implement in a Pardue and a Do function. Pardue seems like a simple map or filter, but it is actually a very powerful and versatile transform. We will not always need all this power and versatility. Bean offers some convenient versions of Pardue transforms for these situations. If you need to To filter or just map or flat map the elements of a pCollection or add keys or extract keys or values, you can use this higher level, more convenient transforms. Just don't forget that do functions offer you very powerful possibilities. Let's see those more in detail. Elements in a pCollection are processing bundles. The division of the collection into bundles is arbitrary and selected by the runner. This allows the runner to choose an appropriate middle ground between persisting results after every element and having to retry everything if there is a failure. For example, a streaming runner may prefer to process and commit small bundles, and a batch runner may prefer to process larger bundles. When processing key and values, a single bundle may contain several different keys. A do function has several methods that can be overridden to control how your code interacts with each data bundle. The main method is process, where each one of the elements is transformed. But there are other methods that are called at different moments during the life cycle of your do function. These methods enable you to control how the data bundles are processed in your do function. In combination with side inputs and side outputs, this opens a myriad of possibilities for writing your do functions. Let's see how these methods work. When a worker starts, it creates an instance of your do function.

## [video_transcript] Video juDY2t6cKRA
Source: https://www.youtube.com/watch?v=juDY2t6cKRA
Time: 126.02-242.82s | https://www.youtube.com/watch?v=juDY2t6cKRA&t=126s
ID: `a0d758aa12d61f3a` | Provenance: `whisper_hq`

Right after creating that instance, it calls the setup method. This method is only called once per worker. This is a good place to start objects such as database connections, network connections, or any other kind of helper process that will be used with all the data bundles. Every time your do function receives a new data bundle, the runner calls the startBundle method of your do function. This is a good place to start tracking your data bundle if you need to, for instance for instance variables or metrics purposes. After startBundle, for every element, the runner will call the process method of your do function. This is where the transform takes place. For that transform, your process method may read state objects or receive side inputs. From the process method, you can also update the state, and this will be shown in the state and timer sections later in this course. If you define timers, these may be called more than once per bundle, depending on the value of the timer. The state and timer sections cover this in more detail too. Once the do function transforms the last element of the bundle, the runner calls the method finishBundle. This method is a good place to do batch calls, for instance if you are updating an external system if your do function is async. Finally, when all the data bundles are processed and the worker is not needed anymore, the runner calls the teardown method. If you started any connection in your setup method, this is the method where you should close those connections. Beware when mutating state in your do function. As a generic rule, always mutate state using state variables rather than class members. The runner may recycle your do function or process the same bundle in different workers for

## [video_transcript] Video juDY2t6cKRA
Source: https://www.youtube.com/watch?v=juDY2t6cKRA
Time: 242.82-262.42s | https://www.youtube.com/watch?v=juDY2t6cKRA&t=242s
ID: `ee102d6c48cddf62` | Provenance: `whisper_hq`

redundancy. Do not mutate external states from your process method and ensure that any state variable is clear in the stored bundle method, otherwise they could contain states from a previous bundle. And remember, a bundle may contain several keys, so store state in maps based on that key.

