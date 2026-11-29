# Unit Testing

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614243` (kind: `video`, order: 25)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614243, https://www.youtube.com/watch?v=PrN__co9DwM

## [page] Testing and CI/CD - Unit Testing | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614243
ID: `4eab126b7ecc33d6` | Provenance: `extracted_page`

# Testing and CI/CD - Unit Testing | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614243

Previous

Mark as completed
Next

## [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 0.21-112.4s | https://www.youtube.com/watch?v=PrN__co9DwM&t=0s
ID: `b6190b7daa4e7d07` | Provenance: `whisper_hq`

Now that we've gotten the overview of the lifecycle, let's take a look at unit testing in some detail. Unit tests are fundamental to all software development, and Beam is no exception. We use unit tests in Beam to assert behavior of one small, testable piece of your production pipeline. These small portions are usually either individual do-funds or p-transforms. These tests should complete quickly, and they should run locally with no dependencies on external systems. To get started with unit testing in Beam Java pipelines, we need a few dependencies. Beam uses JUnit4 for unit testing, and here you can see an example of the dependency section of a Maven POM for a Beam pipeline. In a regular Beam pipeline, the Pipeline object represents your pipeline. TestPipeline is a class included in the Beam SDK specifically for testing transforms. So when writing tests, use TestPipeline in place of Pipeline, where you would create a pipeline object. Unlike Pipeline.create, TestPipeline.create handles setting pipeline options internally. PAssert is another class provided as part of Beam that lets you check the output of your transforms. Assertions on the contents of a P collection are incorporated into the pipeline. These assertions can be checked no matter what kind of pipeline runner is used. used. P-Assert becomes part of your pipeline alongside the transforms. P-Assert works on both local and production runners. Putting this all together, unit tests help you ensure the correct functioning of your pipeline. Your pipeline is made up of due fund subclasses and composite transforms, which might combine multiple due funds. Unit tests let you provide known input to your due funds and composite transforms, then compare the output of those

## [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 112.4-220.96s | https://www.youtube.com/watch?v=PrN__co9DwM&t=112s
ID: `627bd4684700680d` | Provenance: `whisper_hq`

transforms with a verified set of expected outputs. The Apache Beam SDK provides a JUnit rule called TestPipeline for unit testing individual transforms like your DoFund subclasses, composite transforms like your PTransform subclasses, and entire pipelines. You can use TestPipeline on a Beam pipeline runner such as the direct runner or the dataflow runner to apply assertions on the contents of PCollection objects using PAssert as shown in the code snippet here in this minimal example we instantiate a test pipeline then create a test p collection containing some data then we assert that the p collection contains the data we expect in any order one thing to keep in mind when you're developing your pipeline is that it's an anti-pattern to design your pipeline too much around anonymous subclasses of do fun anonymous subclasses make it impossible to test the correctness of the transform without duplicating the code in the test which will quickly become a challenge to maintain anonymous classes are also not as reusable as named subclasses would be so prefer named subclasses to anonymous ones when we compare the right hand code block to the anti-pattern in the left block we see that the do funds are now named subclasses in other words rather than putting the do fund code in line in our pardue we create an instance of the transform named subclasses are easily testable, so we can validate their behavior independently without having to execute the entire pipeline. In addition to the functionality of our transforms, we can and should test our assumptions about how windowed transforms will behave. Beam provides a create.timestamped method which can be used to create timestamped elements in a testing P collection. You can manipulate the

## [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 220.96-329.26s | https://www.youtube.com/watch?v=PrN__co9DwM&t=220s
ID: `f7a35156cad6e3ce` | Provenance: `whisper_hq`

timestamp directly as we do in this example by adding the window duration to the timestamp of the last element. Then, in the right-hand code block, you can see that we apply fixed windows of window duration and perform a count on the windowed elements. We can then assert that the resulting p-collection contains the windowed calculations we expect. Note that windowing takes place in both batch and streaming pipelines. Testing how your windowed transforms behave is useful in both types of pipelines. Speaking of streaming pipelines, let's talk about how to test TestStream is a testing input that generates an unbounded P collection of elements, advancing the watermark and processing time as elements are emitted. After all of the specified elements are emitted, TestStream stops producing output. Each call to a TestStream.Builder method will only be reflected in the state of the pipeline after each method before it has completed and no more progress can be made by the pipeline. A pipeline runner must ensure that no more progress can be made in the pipeline before advancing the state of the test stream. For streaming pipeline tests, we'll use TestStream to create a pipeline object that enables you to model the effect development timings. Let's take a look at what this looks like in code. To use TestStream, you first create a TestStream instance. Then you add timestamped elements to it. You can manipulate the timestamps in the test stream by adjusting the timestamp object and manipulate the position of the watermark using an instant object. Advancing the watermark to infinity closes all windows so that you can perform your windowed calculation and assert on the result. Test stream is supported by the direct runner and the data flow runner.

## [video_transcript] Video PrN__co9DwM
Source: https://www.youtube.com/watch?v=PrN__co9DwM
Time: 329.26-349.7s | https://www.youtube.com/watch?v=PrN__co9DwM&t=329s
ID: `c50e5269ebed309a` | Provenance: `whisper_hq`

Use both to carry out your streaming pipeline tests. can also test more complex streaming interactions. In this example we're asserting on the presence of certain elements in particular panes of a window. We also ensure that for all the panes none have less than three elements or more than five.

