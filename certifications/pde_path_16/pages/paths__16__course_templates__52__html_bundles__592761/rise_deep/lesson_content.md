# What did I walk away with?

Lección de origen: https://www.skills.google/paths/16/course_templates/52/html_bundles/592761
Identificador Rise: `PvGrPT-bFJ80suF4He3pXA6llASsNyvK`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `nIaW6BLwtHhMt9yirQ0wgRl4oz_-yq4n`

In this fourth and final section, it's time to celebrate your completion of the Build Streaming Data Pipelines on Google Cloud course!

Take a listen to a recap of the things you learned, achieved, and what you can do next. You'll hear a wrap up about the critical products you explored, the takeaways from putting all these services together in a data streaming pipeline, and how your hands-on experience enables you to perform more advanced tasks like running AI/ML inference or using reverse ETL to feed live insights back into your system.

## Bloque `cmfwy08cw000f07llerp69tbf`

Click the play button to listen to the audio clip.

## Bloque `cmfwy08cw000g07llex8294zi`

1:40
1x

## Bloque `cmfwy08cw000h07ll16d5e6j9`

Transcript

### Estado visible: Transcript

Transcript

This is the brief on the unified architecture you learned using the Galactic Grand Prix Esports game. You know, you've pretty much mastered how critical services like Pub/Sub, Managed Service for Apache Kafka, Dataflow, BigQuery and Bigtable all work together, right? We're talking handling millions of real-time game events every minute for analysis and, you know, operational smarts. Okay, so what are the big takeaways from putting this all together?

First, you really saw the power of that streaming and ETL pipeline. You've got Pub/Sub and Managed Service for Apache Kafka basically acting as the front door for all that raw, high-volume event data. Think player moves, racecar position, stuff that comes in bursts in a big game. Then Dataflow, that's your auto-scaling workhorse doing all the complex stream transformations, like windowing and aggregation, getting that data ready.

Second, you successfully built out that dual storage strategy for different jobs. Dataflow sends data two ways. Remember, BigQuery acts like your analytical warehouse, great for those complex SQL queries and looking back over time. But then, you've got Bigtable for that ultra-low latency read/write speed, perfect for stuff needed right now, like live leaderboards or spotting cheats instantly.

And finally, this hands-on experience means you can actually close the data loop. You can now do really advanced stuff, like running real-time AML inference right in Dataflow or using reverse ETL to push insights from BigQuery back into the live game via Bigtable or Pub/Sub. Pretty powerful, huh? So yeah, with these skills, you're totally ready to build those scalable, high-performance streaming data platforms that any high-stakes, real-time operation needs.

## Bloque `cmfvlf6uc035v07mm1in25duq`

What you've accomplished

You've mastered the core concepts of building high-stakes, high-volume, low-latency streaming data pipelines. Here’s a summary of the key skills you've developed throughout this course.

## Bloque `cmfvlf6uc035w07mm106oa837`

Topic

 

Key concepts

 

Why it matters

Real-time processing and transformation (ETL)

 

You learned that to build streaming data pipelines, raw event data is read from streaming sources like Pub/Sub or Managed Service for Apache Kafka. From there, the processing stage begins with Dataflow - a foundational tool for ETL, processing raw data and handling transformations. It uses windowing to aggregate continuous, unbounded data streams, and can even act as an inference engine to make machine learning predictions using transforms like MLTransform and RunInference.

 

This topic is critical because raw, chaotic stream data (like player decisions or race car movements) cannot be directly used for analytics or applications without preparation.

 

 

Strategic application serving

 

You learned about the Dual Destination Strategy, which helps you choose between BigQuery and Bigtable based on your needs. BigQuery is best for analysis, dashboards, and long-term storage, while Bigtable is for operational workloads and application backends, like live leaderboards. You also discovered the Feedback Loop (Reverse ETL), where insights from BigQuery are sent back to operational systems like Bigtable to complete the analytical cycle.

 

This topic defines the success of the pipeline by ensuring the processed data lands in the correct destination, meeting the required time to insights.

 

 

High-integrity data ingestion and synchronization

 

You learned that the Storage Write API is Google's recommended streaming mechanism. It's better than older methods because it provides higher throughput and costs less. For data integrity, it uses exactly-once semantics to prevent duplicates, even when there are failures. This same API is also used for BigQuery's native change data capture (CDC), which handles real-time data updates without the need for complex custom solutions.

 

The intake layer is critical because it dictates data quality, latency, cost, and reliability before processing even begins.

 

 

Performance optimization and query design

 

You learned how to optimize Google Cloud data services. For BigQuery, improve performance and cut costs with partitioning (filtering data before a query) and clustering (organizing data within partitions). Creating views also helps. When writing complex queries, use Common Table Expressions (CTEs) to break down subqueries and always filter early.

For Bigtable, achieve low latency by testing on a multi-node cluster with at least 300 GB of data. A heavy pretest is a key step that helps Bigtable distribute reads and writes evenly, and you know that throughput scales linearly with the number of nodes.

 

Optimization is very important for meeting service-level agreements (SLAs) for latency and for controlling costs in BigQuery and Bigtable.

## Bloque `cmfvlf6uc035x07mm6lv8d18s`

Next steps

Now that you've got these fundamental skills, what's next? The world of data engineering is vast, and your journey is just beginning.

## Bloque `cmfvlf6uc035y07mm4nil1u02`

•

Continue learning: Explore additional advanced topics on Google Skills, like those found within the Generative AI for Developers learning path.

•

Keep building: Take on a new project to apply what you've learned. The skills you've developed here are the foundation for building even more complex and powerful data solutions.

## Bloque `cmfvlf6uc035z07mm3amc109p`

What new challenge will you tackle next? We’re excited to see what you build!

## Bloque `cmfvlf6uc036007mmesf97fm4`

Congratulations on completing this training!

## Bloque `cmfvlf6uc036107mm3yw6htgr`

To earn credits, please return to Google Cloud Skills Boost and complete the quiz.

## Bloque `cmfvlf6jv006j07fe6pdge6au`

*(sin texto visible)*

Imagen visible: `images/4e20c0091069e3ad.png`
Descripción: 

Imagen visible: `images/f7dd50f5665cc03b.png`
Descripción: 
