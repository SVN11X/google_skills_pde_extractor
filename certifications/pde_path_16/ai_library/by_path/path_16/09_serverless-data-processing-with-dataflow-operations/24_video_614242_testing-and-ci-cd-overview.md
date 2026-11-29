# Testing and CI/CD Overview

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614242` (kind: `video`, order: 24)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614242, https://www.youtube.com/watch?v=kA3LO8Cr13M

## [page] Testing and CI/CD - Testing and CI/CD Overview | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614242
ID: `59f1671df2315f25` | Provenance: `extracted_page`

# Testing and CI/CD - Testing and CI/CD Overview | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614242

Previous

Mark as completed
Next

## [video_transcript] Video kA3LO8Cr13M
Source: https://www.youtube.com/watch?v=kA3LO8Cr13M
Time: 0.0-105.9s | https://www.youtube.com/watch?v=kA3LO8Cr13M&t=0s
ID: `0656f2d49997ef15` | Provenance: `whisper_hq`

Hi, my name is Vince Gonzalez, and I'm a data engineer with Google Cloud. This module will introduce frameworks and features available to streamline your CICD workflow for data flow pipelines. In this module, we'll cover an overview of testing in CICD. We'll discuss unit testing your beam pipelines, integration tests, artifact building, and considerations around deploying your pipelines. Let's get into the overview. you. Software engineers are no stranger to application life cycle management. After all, that's how we keep applications fresh and up to date. Dataflow pipelines are no different. Dataflow pipelines are authored according to well-understood best practices within software engineering. First, Dataflow pipelines need a comprehensive testing strategy. So we should be implementing unit tests, integration tests, and end-to-end tests to ensure that our pipeline behaves as we expect. The approach to development should also be well-structured. A haphazard rollout can result in corrupted data being written to the sink or disruptions to your downstream applications. Finally, data engineers should strive to validate changes made to pipeline logic and have a rollback plan if there's a bad release. While all these considerations are similar to general application development, there are some key differences to point out. Data pipelines often aggregate data, and this makes them stateful in that they must accumulate the result of some aggregation over time. This means that if you need to update your pipeline, you need to consider any state that may exist in the pipeline you're updating. We'll discuss this in more detail later, but when you change your pipeline, you'll need to account for existing state as well as any changes to the pipeline logic and topology.

## [video_transcript] Video kA3LO8Cr13M
Source: https://www.youtube.com/watch?v=kA3LO8Cr13M
Time: 105.9-213.24s | https://www.youtube.com/watch?v=kA3LO8Cr13M&t=105s
ID: `baa0d380b2769bf4` | Provenance: `whisper_hq`

Changes you make need to be compatible with the pipeline you're updating. If they're not, you might have to devise alternate migration strategies that might require reprocessing data. If you do roll out a bad configuration, you could be dealing with more than just an unpleasant experience for end users. If your pipeline makes non-identity side effects to external systems, you'll have to account for those effects after a rollback. This raises the stakes for ensuring safe releases. Now that we understand some of the challenges that come with testing and deploying data processing applications, let's take a look at what testing and CI-CD look like with Beam and Dataflow. Testing in Beam is well summed up by this diagram. You can read this from the center out, starting with the Beam pipeline itself and some handcrafted test inputs, then moving to other P-Transforms and Dufun subclasses before considering integration testing, testing, which involve real data sources and sinks. So let's talk about unit tests. All pipelines revolve around transforms, and the lowest level we typically deal with in Beam is the Dufun. Since these are essentially functions, we validate their behavior with unit tests that operate on input data sets. They produce output data sets that we validate with assertions. Similarly, we can provide test inputs the entire pipeline, which might include our Dufunds as well as other P-Transforms and Dufund subclasses. We also assert that the results of the entire pipeline are what we expect. For system integration tests, we incorporate a small amount of test data using the actual IOs. This should be a small amount of data since our goal is to ensure the interaction with the IOs produces the expected results.

## [video_transcript] Video kA3LO8Cr13M
Source: https://www.youtube.com/watch?v=kA3LO8Cr13M
Time: 213.24-328.4s | https://www.youtube.com/watch?v=kA3LO8Cr13M&t=213s
ID: `c2405861ea9dfaec` | Provenance: `whisper_hq`

Finally, end-to-end tests use a full testing dataset, which is more representative of the data our pipeline will see in production. Whatever tooling you're using in your CI-CD testing environment, you'll make use of the direct runner, which runs on your local machine, and your production runners, which run on the cloud service of your choice, like Dataflow. The direct runner will be used for local development, unit tests, and small integration tests with your data sources. use your production runner when it's time to do larger integration tests and when you want to test performance and when you want to test pipeline deployment and rollback more broadly the CI CD lifecycle looks something like this it's iterative and moves through a cycle of development artifact building and testing followed by deployment in the development part of the lifecycle we write our code executing unit tests locally using the direct runner and and executing integration tests using the Dataflow runner. As we develop and test, we're committing to source repositories along the way. These commits and pushes trigger the continuous integration system to compile and test our code in an automated manner using Cloud Build or a similar CI system. Once the builds complete successfully, artifacts are deployed first to a pre-production environment where end-to-end tests are run. If these succeed, we deploy to our production environment. Thank you.

