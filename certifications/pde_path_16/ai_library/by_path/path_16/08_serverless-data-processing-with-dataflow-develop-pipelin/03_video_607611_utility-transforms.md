# Utility Transforms

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607611` (kind: `video`, order: 3)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607611, https://www.youtube.com/watch?v=4jESr1MDAMU

## [page] Beam Concepts Review - Utility Transforms | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607611
ID: `5a76ef63addc5b6a` | Provenance: `extracted_page`

# Beam Concepts Review - Utility Transforms | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607611

Previous

Mark as completed
Next

## [video_transcript] Video 4jESr1MDAMU
Source: https://www.youtube.com/watch?v=4jESr1MDAMU
Time: 0.08-109.36s | https://www.youtube.com/watch?v=4jESr1MDAMU&t=0s
ID: `88985585ae6ef3f4` | Provenance: `whisper_hq`

Apache Bean comes with a set of transforms that you can use as the building blocks of your pipeline. Let's learn about those transforms. By combining these blocks you can build complex processing logic that is applied at scale by Dataflow. ParDo lets you apply a function to each one of the elements of a P collection. GroupByKey and Combine are similar. With GroupByKey you put all the elements with the same key together in the same worker. If your group is very large, or your data is very skewed, you have a so-called hotkey, and you are going to apply a commutative and associative operation, you can use combine instead. Combine will make the transformation in a hierarchy of several steps. For large groups, this will have much better performance than group-by-key. Co-group-by-key lets you join two peak collections by a common key. You can create a left or right outer joint, inner joints and so on using Cogroup by key. Flatten also receives two or more input P-collections and fuses them together. But please do not confuse flatten with joints or with Cogroup by key. If two P-collections contain exactly the same type, they can be fused together in just one P-collection using the flatten transform. transform. However, with joins and with co-group by key, you have two p-collections but typically with different value types that share a common key. Partition is in a way the opposite of flatten. It divides your p-collection into several output p-collections by applying a and a function that assigns a group ID to each element in the input P collection.

