# Data Shape

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614237` (kind: `video`, order: 19)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614237, https://www.youtube.com/watch?v=Rr0MNKbrstg

## [page] Performance - Data Shape | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614237
ID: `22a8debb3469093e` | Provenance: `extracted_page`

# Performance - Data Shape | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614237

Previous

Mark as completed
Next

## [video_transcript] Video Rr0MNKbrstg
Source: https://www.youtube.com/watch?v=Rr0MNKbrstg
Time: 0.69-136.25s | https://www.youtube.com/watch?v=Rr0MNKbrstg&t=0s
ID: `72f267badb733790` | Provenance: `whisper_hq`

In this section, we will discuss the effects of data shape on a pipeline's performance. Unique characteristics of data you are processing also affect the performance of data flow pipelines. For example, data skew often results in unbalanced data processing. As discussed in the Serverless Data Processing with Data Flow course, operations like group by key merge multiple P collections into one. during a group by key or combine operation keys will be shuffled to workers all values related to one key will be sent to the same machine throughout the process this can be a problem when the data you are processing is skewed for example columns used as keys that are nullable often end up being hotkeys to mitigate the hotkey issue we can use one of the following three techniques. The first one is to use the helper API with fanout. This allows for the definition of intermediate workers before the final combine step. Another similar API is with hotkey fanout. It is available for combine per key and allows for a function to determine intermediate steps. Using data flow shuffle for batch or streaming services also alleviates this issue. The Dataflow shuffle or streaming service offloads the shuffle operation to a backend service. This means that shuffle operation is not constrained by resources available on a single worker machine. The Dataflow service makes it easier to detect and surface hotkeys. To do so, set hotkey logging enabled flag to true. Enabling this flag will print specific keys that are bottleneck which can help Dataflow developers to implement custom logic for those specific keys. Without the flag, Dataflow service will print if they think they detected a hotkey but cannot reveal what the key is. Keyspace used in your pipeline also has an

## [video_transcript] Video Rr0MNKbrstg
Source: https://www.youtube.com/watch?v=Rr0MNKbrstg
Time: 136.25-211.97s | https://www.youtube.com/watch?v=Rr0MNKbrstg&t=136s
ID: `7bcbe4815fd248cf` | Provenance: `whisper_hq`

impact on its performance. For example, the maximum amount of parallelism is determined by the number of keys. More machines will not be able to do any more work if your key space is limited. Below are some general guidelines regarding key space. Too few keys is bad. It's hard to share workload and per key ordering will keep performance if your pipeline key space is limited. Too many keys can also lead to issues. It can be bad too. Overhead starts to creep in if your key space is very large. If the key space is very large, consider using hashes separating keys out internally. This is especially useful if keys carry date-time information. In this case, you can reuse processing keys from the past that are no longer active, essentially for free. Pro tip, if windows are distinct, the window can be added as part of the key to shard work across more workers. adding the window to the key improves the ability of the system to parallelize processing since those keys can now be processed in parallel on different machines since they are now recognized as unrelated.

