# Course Introduction

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607609` (kind: `video`, order: 1)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607609, https://www.youtube.com/watch?v=LUockM4IAQ8

## [page] Introduction - Course Introduction | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607609
ID: `50d23560707c1656` | Provenance: `extracted_page`

# Introduction - Course Introduction | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607609

Previous

Mark as completed
Next

## [video_transcript] Video LUockM4IAQ8
Source: https://www.youtube.com/watch?v=LUockM4IAQ8
Time: 0.42-114.48s | https://www.youtube.com/watch?v=LUockM4IAQ8&t=0s
ID: `c660c30fc833cd39` | Provenance: `whisper_hq`

Hi, and welcome to the second installment of the Serverless Data Processing with Dataflow series, Developing Pipelines on Dataflow. My name is Mehran Nazeer, and I'm a product manager with Dataflow. If you've been following the data engineering progression thus far, you've learned about different Google Cloud services that you can use for your data processing needs. You might have picked to go deeper on Dataflow, Google Cloud's unified batch and streaming processing engine that's serverless, fast, and cost-effective. If you've taken the Dataflow Foundations course, the first part of this course series, you likely understand Dataflow's IAM, quotas, and security model, as well as hold a conceptual grasp of the Beam Portability Framework and how Dataflow separates compute and storage with Shuffle and Streaming Engine. If you remember, there are three ways to launch a Dataflow pipeline. One, launching a template using the Create Job Wizard in Cloud Console. You don't have to write code with this option. All you have to do is select your desired template from a dropdown menu, fill out a few fields, and your job can be deployed. We covered this workflow briefly in the Building Batch Pipelines course in the Data Engineering curriculum. Two, authoring a pipeline using the Apache Beam SDK and launching from your development environment. This can mean writing a pipeline using the Java SDK in an interactive development environment like IntelliJ, or using a read eval print loop workflow with the Python SDK using a Jupyter Notebook. We introduced the building blocks of the Apache MSDK in the data engineering course. And three, writing a SQL statement and launching it in the Dataflow SQL UI. Dataflow SQL lets you launch Dataflow jobs using the familiar semantics of SQL.

## [video_transcript] Video LUockM4IAQ8
Source: https://www.youtube.com/watch?v=LUockM4IAQ8
Time: 114.48-235.09s | https://www.youtube.com/watch?v=LUockM4IAQ8&t=114s
ID: `020f7486ab16b2bf` | Provenance: `whisper_hq`

It includes streaming extensions that allow you to express logic for handling data in real time. In this second installment of the Dataflow course series, we're going to be diving deeper on number two, developing pipelines using the Beam SDK, and we'll dedicate one module to number three, Dataflow SQL. Developing your pipelines using the SDK allows you to tap into the full suite of possibilities afforded by the Beam model and is often the choice of our most advanced users. Let's take a look at what we'll be covering in the Developing Pipelines with Dataflow course. We will first spend some time refreshing the concepts covered in earlier courses. More specifically, we will be reviewing the building blocks of the Beam programming model. We will then review windows, watermarks, and triggers introduced in our Building Streaming Analytics Systems course and expanded upon in this course. Next, we will review sources and sinks, which represent the extract and the load of your extract transform load or ETL pattern. From there, we'll introduce schemas, which give developers a way to express structured data in their beam pipelines. In the next module, we will cover state and timers. These powerful primitives unlock new use cases by giving developers fine-grained control over in-flight data. After we have laid the foundations of the Beam SDK, we will discuss best practices and review common patterns that maximize performance for your Dataflow pipelines. We will dive into two domain-specific languages, SQL and DataFrames. We'll explore how SQL is implemented with Beam and Dataflow, then examine Beam DataFrames, an API that gives developers a similar interface to the popular Pandas open source project. Our last module will cover Beam Notebooks, an interface for Python developers

## [video_transcript] Video LUockM4IAQ8
Source: https://www.youtube.com/watch?v=LUockM4IAQ8
Time: 235.09-245.17s | https://www.youtube.com/watch?v=LUockM4IAQ8&t=235s
ID: `61406f6aee2cca61` | Provenance: `whisper_hq`

to onboard onto the Beam SDK and develop their pipelines iteratively in a Jupyter Notebook environment. We'll wrap up the course with a summary of all the concepts covered.

