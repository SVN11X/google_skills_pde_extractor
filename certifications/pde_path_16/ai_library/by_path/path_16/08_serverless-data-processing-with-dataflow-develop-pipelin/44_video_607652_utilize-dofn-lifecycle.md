# Utilize DoFn lifecycle

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607652` (kind: `video`, order: 44)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607652, https://www.youtube.com/watch?v=3fKYk515Wn0

## [page] Best Practices - Utilize DoFn lifecycle | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607652
ID: `ab4a5d312d7f7ab6` | Provenance: `extracted_page`

# Best Practices - Utilize DoFn lifecycle | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607652

Previous

Mark as completed
Next

## [video_transcript] Video 3fKYk515Wn0
Source: https://www.youtube.com/watch?v=3fKYk515Wn0
Time: 0.0-95.36s | https://www.youtube.com/watch?v=3fKYk515Wn0&t=0s
ID: `d93b5e1d92f8d232` | Provenance: `whisper_hq`

Doofens play an important role in data flow pipelines. They allow users to transform each input element. In this section, we'll explore how we can leverage the lifecycle of Doofen objects for micro-batching if required. It's common to invoke external APIs as part of your pipeline. While working on big data use cases, it is easy to overwhelm an external service endpoint if you make a single call for each element flowing through the system, especially if you haven't applied any reducing functions. If you remember what we covered in the Beam Concepts review module, you will remember this is what the lifecycle of a DOFUN looks like. We recommend batching calls to external systems by leveraging start bundle and finish bundle lifecycle elements. The code snippets here shows pseudocode to override start bundle and finish bundle functions of Doofen. For micro-batching, you can initialize or reset the batch in start bundle and commit it in the finishBundle function. Remember, depending on runner implementation, startBundle and finishBundle may be called multiple times. To process more than one bundle, it is important to reset variables appropriately while using lifecycle functions of DoFn.

