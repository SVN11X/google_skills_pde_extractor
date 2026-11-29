# Beam DataFrames

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607660` (kind: `video`, order: 52)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607660, https://www.youtube.com/watch?v=LdempJbwwJo

## [page] Dataflow SQL and DataFrames - Beam DataFrames | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607660
ID: `9f74f317c0f238d3` | Provenance: `extracted_page`

# Dataflow SQL and DataFrames - Beam DataFrames | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607660

Previous

Mark as completed
Next

## [video_transcript] Video LdempJbwwJo
Source: https://www.youtube.com/watch?v=LdempJbwwJo
Time: 0.16-126.2s | https://www.youtube.com/watch?v=LdempJbwwJo&t=0s
ID: `f1a13e47f2a6a8cf` | Provenance: `whisper_hq`

In the last but not least part of this module, let's discover how we can also leverage another API used widely, DataFrames. The Apache Beam Python SDK provides a DataFrame API for working with Pandas-like DataFrame objects. The feature lets you convert a P collection to a DataFrame and then interact with the DataFrame using the standard methods available on the Pandas DataFrame API, like the example in the slides adding up total prices grouped by recipe. The DataFrame API is built on top of the Pandas implementation, and Pandas DataFrame methods are invoked on subsets of the datasets in parallel. The big difference between Beam DataFrames and Pandas DataFrames is that operations are deferred by the Beam API to support the Beam parallel processing model. You can think of Beam DataFrames as a domain-specific language for Beam pipelines, similar to beam sql dataframes is a dsl built into the beam python sdk using this dsl you can create pipelines without referring standard beam constructs like produce and combine per keys the beam dataframe api is intended to provide access to a familiar programming interface within a beam pipeline in some cases the dataframe api can also improve pipeline efficiency by deferring to the highly efficient vectorized Pandas implementation. Let's introduce the first primitive, groupby. The more primitive groupby-key, combine-per-key, and tuple-combine-fn are significantly more verbose and less intuitive. You've already seen some examples of this when we cover schemas with the Java SDK. A group-by operation involves some combination of splitting the object, applying a function, and combining the results. These can be used to group large amounts of data and compute operations on these groups

## [video_transcript] Video LdempJbwwJo
Source: https://www.youtube.com/watch?v=LdempJbwwJo
Time: 126.2-250.4s | https://www.youtube.com/watch?v=LdempJbwwJo&t=126s
ID: `eb053b6571d1638d` | Provenance: `whisper_hq`

using an arbitrary expression like the example above, producing the expected results. It's also possible to use the DataFrame API by passing a function to DataFrameTransform. DataFrameTransform is similar to SQLTransform from the Beam SQL DSL that we introduced before. Where SQLTransform translates a SQL query to a PTransform, a DataFrameTransform is a PTransform that applies a function that takes and returns DataFrames. A DataFrameTransform can be particularly useful if you have a standalone function that can be called both on BIM and on ordinary Pandas data frames. DataFrameTransform can accept and return multiple P-collections by name and by keyword, as shown in the following examples. This last slide demonstrates how simple it is to convert P-collections to BIM data frames and vice versa. data frames are deferred, like the rest of the BIM API, as a result, there are some limitations on what you can do with BIM data frames, compared to the standard Pandas implementation. Again, because all operations are deferred, the result of a given operation might not be available for control flow or interactive visualizations. For example, you can compute some but you can't branch on the result result columns must be computable without access to data for example you can't use transpose also p collections in beam are inherently unordered so pandas operations that are sensitive to the ordering of rows are unsupported for example order-sensitive operations such as shift, commmax, commune, head, and tail are not supported. With BIM data frames, computation doesn't take place until the pipeline runs. Before that, only the shape or schema of the result is known, meaning that you can work with

## [video_transcript] Video LdempJbwwJo
Source: https://www.youtube.com/watch?v=LdempJbwwJo
Time: 250.4-290.72s | https://www.youtube.com/watch?v=LdempJbwwJo&t=250s
ID: `4d0042bc9af8490e` | Provenance: `whisper_hq`

the names and types of the columns, but not the result data itself. Here we can see the hello world example in data processing, counting words. We first need to map the source data to a schema to be able to see these more expressive APIs. We then need to convert to DataFrame before we can apply a groupBy function to aggregate the sum by word to obtain the word count. And lastly, like in Pandas DataFrame, we can directly save the results with with the toCSB method. Finally, data frames can also be converted back to schema P collections.

