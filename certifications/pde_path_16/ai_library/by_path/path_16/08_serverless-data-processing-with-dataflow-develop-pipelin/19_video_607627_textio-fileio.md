# TextIO & FileIO

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607627` (kind: `video`, order: 19)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607627, https://www.youtube.com/watch?v=MYjMPHRrzts

## [page] Sources and Sinks - TextIO & FileIO | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607627
ID: `4b97d4b001a19dda` | Provenance: `extracted_page`

# Sources and Sinks - TextIO & FileIO | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607627

Previous

Mark as completed
Next

## [video_transcript] Video MYjMPHRrzts
Source: https://www.youtube.com/watch?v=MYjMPHRrzts
Time: 0.32-134.35s | https://www.youtube.com/watch?v=MYjMPHRrzts&t=0s
ID: `4e82e482b3b8fd0c` | Provenance: `whisper_hq`

TextIO and FileIO are useful sources and syncs when you need to work with text or files respectively. Let's dive into an example in Java for TextIO. This is a simple read using TextIO. There are various different read methods available for TextIO. Now let's take a look at a couple of Python examples. In the first example, you provide a file name as the first step, and pass that into the second step, which uses the file name to read from a file. This is an example where the second step is also a source, and not necessarily the first step. For the second example, you're reading from a file by passing in the file name. Use the method that best suits your needs. Here is an example of file I.O. in Java using a file match pattern. The match keyword and the argument file pattern will allow you to search for a pattern as seen here. You are able to use the file name and other metadata as part of the read. In the Python example shown here, you are mapping the file to the variable x, and using the object to access the contents and the metadata. All pattern matching is useful when you need to grab a range of files. Beam File I.O. is also able to continuously monitor a location for a particular pattern. This Java example will monitor the location every 30 seconds for an hour to see if new files match the pattern provided. This pattern is useful for times when you have files flowing in but have a sliding in the window in which they will arrive. Here's another example. But rather than providing the file names, you read off a message queue, such as PubSub, using PubSub I.O. Certain systems, like Google Cloud Storage, have the native ability to trigger a message to PubSub on metadata changes. The message is then parsed to return the file name for the subsequent step that can now

## [video_transcript] Video MYjMPHRrzts
Source: https://www.youtube.com/watch?v=MYjMPHRrzts
Time: 134.35-231.66s | https://www.youtube.com/watch?v=MYjMPHRrzts&t=134s
ID: `2d0b4fce21853200` | Provenance: `whisper_hq`

target a file for a read. This method lets you read a stream of files. Contextual I.O. provides many mechanisms to enhance the behavior of text reading. Historically, when more complicated text I.O.'s reads are required, you are relegated to using File I.O. Contextual I.O. lets you use Text I.O. for those use cases. For example, you are able to return things such as ordinal position or read multi-line CSV records. this is an example of a sync written in java using text.io to write your output to a file you can write to many different file systems and object stores here is another example of a simple write using text.io this time in python dynamic destinations allow you to determine the sync destination at runtime you can invoke this with the write dynamic function in java this example allows you to use the transaction type to determine the file name in this python example you take the dynamic destinations a step further by writing to different sinks depending on the characteristics of the data in this example the record type determines the destination file type dynamic destinations are useful when you are unsure of the specific destination at runtime. In these examples, you can expand the range of your destinations without altering the code.

