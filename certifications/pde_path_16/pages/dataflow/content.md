# Dataflow

Origen: https://cloud.google.com/dataflow/

[Join us Nov 4 to discover innovations in databases, analytics, BI and storage for trusted agents. Register now.](https://cloudonair.withgoogle.com/events/trusted-agents-real-outcomes-agentic-data-cloud)

# Dataflow

## Real-time data intelligence

Maximize the potential of your real-time data. Dataflow is a fully managed streaming platform that is easy-to-use and scalable to help accelerate real-time decision making and customer experiences.

Get started for free

Contact sales

New customers get $300 in free credits to spend on Dataflow.

### Dataflow highlights

- [Leverage real-time data to power gen AI and ML use cases](/products/dataflow?hl=en#features)
- [Deliver rich, personalized experiences to your customers](/products/dataflow?hl=en#common-uses)
- [Real-time ETL and data integration into BigQuery](/products/dataflow?hl=en#common-uses)

---

- [Learn Dataflow in under two minutes

  1:48 min video](https://youtube.com/watch?v=XdsuDOQ9nkU)

Features

### Use streaming AI and ML to power gen AI models in real time

Real-time data empowers AI/ML models with the latest information, enhancing prediction accuracy. [Dataflow ML](https://cloud.google.com/dataflow/docs/machine-learning#dataflow-ml) simplifies deployment and management of complete ML pipelines. We offer [ready-to-use patterns](https://cloud.google.com/dataflow/docs/machine-learning#prediction-and-inference-with-hub-models) for personalized recommendations, fraud detection, threat prevention, and more. Build [streaming AI](https://cloud.google.com/dataflow/docs/machine-learning/gemma) with Gemini platform, Gemini models, and [Gemma models,](https://developers.googleblog.com/en/gemma-for-streaming-ml-with-dataflow/) run remote inference, and streamline data processing with MLTransform. Enhance MLOps and ML job efficiency with [Dataflow GPU](https://cloud.google.com/dataflow/docs/gpu/gpu-support) and [right-fitting](https://cloud.google.com/dataflow/docs/guides/right-fitting) capabilities.

[Blog

How Shopify improved consumer search intent with real-time ML using Dataflow

Read the story](https://cloud.google.com/blog/products/data-analytics/how-shopify-improved-consumer-search-intent-with-real-time-ml)

### Enable advanced streaming use cases at enterprise scale

Dataflow is a fully managed service that uses open source [Apache Beam SDK](https://beam.apache.org/get-started/) to enable advanced streaming use cases at enterprise scale. It offers rich capabilities for [state and time](https://beam.apache.org/get-started/), [transformations](https://beam.apache.org/documentation/programming-guide/#applying-transforms), and [I/O connectors](https://beam.apache.org/documentation/io/connectors/). Dataflow scales to 4K workers per job and routinely processes petabytes of data. It features [autoscaling](https://cloud.google.com/dataflow/docs/horizontal-autoscaling) for optimal resource utilization in both batch and streaming pipelines.

[Learn more about Apache Beam and Dataflow

5:39](https://www.youtube.com/watch?v=65lmwL7rSy4&list=PLc4EyrNZridc6mllWYgW-VnNpgvZQoZtX&index=16&t=17s)

### Deploy multimodal data processing for gen AI

Dataflow enables parallel ingestion and transformation of [multimodal data](https://cloud.google.com/dataflow/docs/notebooks/run_inference_multi_model) like images, text, and audio. It applies specialized feature extraction for each modality, then fuses these features into a unified representation. This fused data feeds into generative AI models, empowering them to create new content from the diverse inputs. Internal Google teams leverage Dataflow and [FlumeJava](https://research.google/pubs/flumejava-easy-efficient-data-parallel-pipelines/) to organize and compute model predictions for a large pool of available input data with no latency requirements.

### Accelerate time to value with templates and notebooks

Dataflow has tools that make it easy to get started. [Dataflow templates](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates#streaming-templates) are pre-designed blueprints for stream and batch processing and are optimized for efficient CDC and BigQuery data integration. [Iteratively build pipelines](https://cloud.google.com/dataflow/docs/guides/interactive-pipeline-development) with the latest data science frameworks from the ground up with Notebooks in Gemini platform and deploy with the [Dataflow runner](https://cloud.google.com/dataflow/docs/runner-v2). Dataflow [job builder](https://cloud.google.com/dataflow/docs/guides/job-builder) is a visual UI for building and running Dataflow pipelines in the Google Cloud console, without writing code. For a more integrated development experience, you can also leverage the [Data Agent Kit](https://docs.cloud.google.com/data-cloud-extension) to manage data assets, run queries, and deploy data pipelines directly from your preferred IDE.

### Save time with smart diagnostics and monitoring tools

Dataflow offers comprehensive diagnostics and monitoring tools. [Straggler detection](https://cloud.google.com/dataflow/docs/guides/troubleshoot-streaming-stragglers) automatically identifies performance bottlenecks, while [data sampling](https://cloud.google.com/dataflow/docs/guides/data-sampling#:~:text=Data%20sampling%20lets%20you%20observe,a%20running%20or%20completed%20job.) allows observing data at each pipeline step. [Dataflow Insights](https://cloud.google.com/dataflow/docs/guides/using-dataflow-insights) offer recommendations for job improvements. The Dataflow UI provides rich monitoring tools, including [job graphs](https://cloud.google.com/dataflow/docs/guides/job-graph), [execution details](https://cloud.google.com/dataflow/docs/concepts/execution-details), [metrics](https://cloud.google.com/dataflow/docs/guides/using-monitoring-intf), [autoscaling dashboards](https://cloud.google.com/dataflow/docs/guides/autoscaling-metrics), and [logging](https://cloud.google.com/dataflow/docs/guides/logging). Dataflow also features a [job cost monitoring UI](https://cloud.google.com/dataflow/docs/guides/monitoring-overview#cost) for easy cost estimation.

### Built-in governance and security

Dataflow helps you protect your data in a number of ways: encrypting data in use with confidential VM support; customer managed encryption keys (CMEK); VPC Service Controls integration; turning off public IPs. [Dataflow audit logging](https://cloud.google.com/dataflow/docs/audit-logging) gives your organization the visibility into Dataflow usage and helps answer the question “Who did what, where, and when?" for better governance.

How It Works

### Dataflow is a fully managed platform for batch and streaming data processing. It enables scalable ETL pipelines, real-time stream analytics, real-time ML, and complex data transformations using Apache Beam's unified model, all on serverless Google Cloud infrastructure.

Try Dataflow free

[1:48](https://youtube.com/watch?v=XdsuDOQ9nkU)

Learn Dataflow in a minute, including how it works and common use cases

Common Uses

### Real-time analytics

##### **Bring in streaming data for real-time analytics and operational pipelines**

Start your data streaming journey by integrating your streaming data sources ([Pub/Sub](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-pubsub), [Kafka](https://cloud.google.com/dataflow/docs/guides/templates/provided/kafka-to-bigquery), [CDC events](https://cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-change-streams-to-bigquery), user clickstream, logs, and sensor data) into [BigQuery](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-subscription-to-bigquery), [Google Cloud Storage](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-avro) data lakes, Spanner, Bigtable, SQL stores, [Splunk](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-splunk), Datadog, and more. Explore [optimized Dataflow templates](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates) to set up your pipelines in a few clicks, no code. Add custom logic to your template jobs with [integrated UDF builder](https://cloud.google.com/dataflow/docs/guides/templates/create-template-udf) or create custom ETL pipelines from scratch using the full power of [Beam transforms](https://beam.apache.org/documentation/programming-guide/#transforms) and [I/O connectors](https://beam.apache.org/documentation/io/connectors/) ecosystem. Dataflow is also commonly used to reverse ETL processed data from BigQuery to OLTP stores for fast lookups and serving end users. It is a [common pattern](https://cloud.google.com/blog/products/data-analytics/guide-to-common-cloud-dataflow-use-case-patterns-part-1) for Dataflow to write streaming data to multiple storage locations.

Explore Dataflow templates allow you to deploy a pre-packaged Dataflow pipeline for deployment

streaming analytics on Google Cloud architecture

- [Google Cloud Managed Service for Apache Kafka is now generally available](https://cloud.google.com/products/managed-service-for-apache-kafka)
- [Stream data with SQL using BigQuery continuous queries now in preview](https://cloud.google.com/bigquery/docs/continuous-queries-introduction)

Launch [your first Dataflow job](https://cloud.google.com/dataflow/docs/quickstarts/create-streaming-pipeline-template) and take our self-guided course on [Dataflow foundations](https://www.cloudskillsboost.google/course_templates/218?catalog_rank=%7B%22rank%22%3A1%2C%22num_filters%22%3A1%2C%22has_search%22%3Atrue%7D&search_id=29655068).

#### Tutorials, quickstarts, & labs

##### **Bring in streaming data for real-time analytics and operational pipelines**

Start your data streaming journey by integrating your streaming data sources ([Pub/Sub](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-pubsub), [Kafka](https://cloud.google.com/dataflow/docs/guides/templates/provided/kafka-to-bigquery), [CDC events](https://cloud.google.com/dataflow/docs/guides/templates/provided/cloud-spanner-change-streams-to-bigquery), user clickstream, logs, and sensor data) into [BigQuery](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-subscription-to-bigquery), [Google Cloud Storage](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-avro) data lakes, Spanner, Bigtable, SQL stores, [Splunk](https://cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-splunk), Datadog, and more. Explore [optimized Dataflow templates](https://cloud.google.com/dataflow/docs/guides/templates/provided-templates) to set up your pipelines in a few clicks, no code. Add custom logic to your template jobs with [integrated UDF builder](https://cloud.google.com/dataflow/docs/guides/templates/create-template-udf) or create custom ETL pipelines from scratch using the full power of [Beam transforms](https://beam.apache.org/documentation/programming-guide/#transforms) and [I/O connectors](https://beam.apache.org/documentation/io/connectors/) ecosystem. Dataflow is also commonly used to reverse ETL processed data from BigQuery to OLTP stores for fast lookups and serving end users. It is a [common pattern](https://cloud.google.com/blog/products/data-analytics/guide-to-common-cloud-dataflow-use-case-patterns-part-1) for Dataflow to write streaming data to multiple storage locations.

Explore Dataflow templates allow you to deploy a pre-packaged Dataflow pipeline for deployment

streaming analytics on Google Cloud architecture

- [Google Cloud Managed Service for Apache Kafka is now generally available](https://cloud.google.com/products/managed-service-for-apache-kafka)
- [Stream data with SQL using BigQuery continuous queries now in preview](https://cloud.google.com/bigquery/docs/continuous-queries-introduction)

Launch [your first Dataflow job](https://cloud.google.com/dataflow/docs/quickstarts/create-streaming-pipeline-template) and take our self-guided course on [Dataflow foundations](https://www.cloudskillsboost.google/course_templates/218?catalog_rank=%7B%22rank%22%3A1%2C%22num_filters%22%3A1%2C%22has_search%22%3Atrue%7D&search_id=29655068).

### Real-time ETL and data integration

##### Modernize your data platform with real-time data

Real-time ETL and integration process and write data immediately, enabling rapid analysis and decision-making. Dataflow's serverless architecture and streaming capabilities make it ideal for building real-time ETL pipelines. Dataflow's ability to autoscale ensures efficiency and scale, while its support for various data sources and destinations simplifies integration.

See the Google Cloud sketch for real-time ETL and data integration with Dataflow

Real-time ETL architecture

- [Video: Dataflow for real-time ETL and integration](https://www.youtube.com/watch?v=S_eDmQYMRg8)
- [Solution guide and GitHub repository: ETL and data integration](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/ETL_integration.md)
- [Video: Replicate MySQL data to BigQuery using Dataflow](https://www.youtube.com/watch?v=ja8PzZaDOk0)

Build your fundamentals with batch processing on Dataflow with this [Google Cloud Skills Boost course](https://www.cloudskillsboost.google/course_templates/53?catalog_rank=%7B%22rank%22%3A4%2C%22num_filters%22%3A1%2C%22has_search%22%3Atrue%7D&search_id=29654888).

#### Tutorials, quickstarts, & labs

##### Modernize your data platform with real-time data

Real-time ETL and integration process and write data immediately, enabling rapid analysis and decision-making. Dataflow's serverless architecture and streaming capabilities make it ideal for building real-time ETL pipelines. Dataflow's ability to autoscale ensures efficiency and scale, while its support for various data sources and destinations simplifies integration.

See the Google Cloud sketch for real-time ETL and data integration with Dataflow

Real-time ETL architecture

- [Video: Dataflow for real-time ETL and integration](https://www.youtube.com/watch?v=S_eDmQYMRg8)
- [Solution guide and GitHub repository: ETL and data integration](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/ETL_integration.md)
- [Video: Replicate MySQL data to BigQuery using Dataflow](https://www.youtube.com/watch?v=ja8PzZaDOk0)

Build your fundamentals with batch processing on Dataflow with this [Google Cloud Skills Boost course](https://www.cloudskillsboost.google/course_templates/53?catalog_rank=%7B%22rank%22%3A4%2C%22num_filters%22%3A1%2C%22has_search%22%3Atrue%7D&search_id=29654888).

### Real-time ML and gen AI

##### **Act in real time with streaming ML / AI**

Split second decisions drive business value. [Dataflow Streaming AI and ML](https://cloud.google.com/dataflow/docs/machine-learning) enable customers to implement low latency predictions and inferences, real-time personalization, threat detection, fraud prevention, and many more use cases where real-time intelligence matters. [Preprocess data with MLTransform](https://cloud.google.com/dataflow/docs/machine-learning/ml-preprocess-data), which allows you to focus on transforming your data and away from writing complex code or managing underlying libraries. [Make predictions](https://cloud.google.com/dataflow/docs/notebooks/run_inference_generative_ai) to your generative AI model using RunInference.

See the Google Cloud sketch for real-time ML and generative AI with Dataflow

- [Video: Real-time ML and Generative AI with Dataflow](https://www.youtube.com/watch?v=CpJz2BvFnJg)
- [Solution guide and GitHub repository: Gen AI and machine learning inference](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/GenAI_ML.md)
- [Real-time anomaly detection with streaming and AI](https://cloud.google.com/blog/products/data-analytics/anomaly-detection-using-streaming-analytics-and-ai)

#### Tutorials, quickstarts, & labs

##### **Act in real time with streaming ML / AI**

Split second decisions drive business value. [Dataflow Streaming AI and ML](https://cloud.google.com/dataflow/docs/machine-learning) enable customers to implement low latency predictions and inferences, real-time personalization, threat detection, fraud prevention, and many more use cases where real-time intelligence matters. [Preprocess data with MLTransform](https://cloud.google.com/dataflow/docs/machine-learning/ml-preprocess-data), which allows you to focus on transforming your data and away from writing complex code or managing underlying libraries. [Make predictions](https://cloud.google.com/dataflow/docs/notebooks/run_inference_generative_ai) to your generative AI model using RunInference.

See the Google Cloud sketch for real-time ML and generative AI with Dataflow

- [Video: Real-time ML and Generative AI with Dataflow](https://www.youtube.com/watch?v=CpJz2BvFnJg)
- [Solution guide and GitHub repository: Gen AI and machine learning inference](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/GenAI_ML.md)
- [Real-time anomaly detection with streaming and AI](https://cloud.google.com/blog/products/data-analytics/anomaly-detection-using-streaming-analytics-and-ai)

### Marketing intelligence

##### Transform your marketing with real-time insights

Real-time marketing intelligence analyzes current market, customer, and competitor data for quick, informed decisions. It enables agile responses to trends, behaviors, and competitive actions, transforming marketing. Benefits include:

- Real-time omnichannel marketing with personalized offers
- Improved customer relationship management through personalized interactions
- Agile marketing mix optimization
- Dynamic user segmentation
- Competitive intelligence for staying ahead
- Proactive crisis management on social media

See the Google Cloud sketch for marketing intelligence with Dataflow

Marketing intelligence architecture

- [Video: Real-time marketing intelligence with Dataflow](https://www.youtube.com/watch?v=IcowYOjH4wM)
- [Solution guide and GitHub repository: Marketing intelligence inference](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/Marketing_Intelligence.md)

#### Tutorials, quickstarts, & labs

##### Transform your marketing with real-time insights

Real-time marketing intelligence analyzes current market, customer, and competitor data for quick, informed decisions. It enables agile responses to trends, behaviors, and competitive actions, transforming marketing. Benefits include:

- Real-time omnichannel marketing with personalized offers
- Improved customer relationship management through personalized interactions
- Agile marketing mix optimization
- Dynamic user segmentation
- Competitive intelligence for staying ahead
- Proactive crisis management on social media

See the Google Cloud sketch for marketing intelligence with Dataflow

Marketing intelligence architecture

- [Video: Real-time marketing intelligence with Dataflow](https://www.youtube.com/watch?v=IcowYOjH4wM)
- [Solution guide and GitHub repository: Marketing intelligence inference](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/Marketing_Intelligence.md)

### Clickstream analytics

##### Optimize and personalize web and app experiences

Real-time clickstream analytics empower businesses to analyze user interactions on websites and apps instantly. This unlocks real-time personalization, A/B testing, and funnel optimization, leading to increased engagement, faster product development, reduced churn, and enhanced product support. Ultimately, it enables a superior user experience and drives business growth through dynamic pricing and personalized recommendations.

See the Google Cloud sketch for real-time clickstream analytics with Dataflow

Clickstream analytics

- [Video: Clickstream analytics with Dataflow](https://www.youtube.com/watch?v=CLd_yDCyUkg&list=PLIivdWyY5sqJx1cQBiySsTn7cFSpcmNqC)
- [Solution guide and GitHub repository: Clickstream analytics](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/Clickstream_Analytics.md)

#### Tutorials, quickstarts, & labs

##### Optimize and personalize web and app experiences

Real-time clickstream analytics empower businesses to analyze user interactions on websites and apps instantly. This unlocks real-time personalization, A/B testing, and funnel optimization, leading to increased engagement, faster product development, reduced churn, and enhanced product support. Ultimately, it enables a superior user experience and drives business growth through dynamic pricing and personalized recommendations.

See the Google Cloud sketch for real-time clickstream analytics with Dataflow

Clickstream analytics

- [Video: Clickstream analytics with Dataflow](https://www.youtube.com/watch?v=CLd_yDCyUkg&list=PLIivdWyY5sqJx1cQBiySsTn7cFSpcmNqC)
- [Solution guide and GitHub repository: Clickstream analytics](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/Clickstream_Analytics.md)

### Real-time log replication and analytics

##### Centralized log management and analytics

Google Cloud logs can be replicated to third-party platforms like Splunk using Dataflow for near real-time log processing and analytics. This solution provides centralized log management, compliance, auditing, and analytics capabilities while reducing cost and improving performance.

See the Google Cloud sketch for real-time clickstream analytics with Dataflow

Log analytics architecture

- [Video: Log replication and analytics with Dataflow](https://www.youtube.com/watch?v=Y9uAe4PeLjw)
- [Solution guide and GitHub repository: Log replication and analytics](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/Log_replication.md)

#### Tutorials, quickstarts, & labs

##### Centralized log management and analytics

Google Cloud logs can be replicated to third-party platforms like Splunk using Dataflow for near real-time log processing and analytics. This solution provides centralized log management, compliance, auditing, and analytics capabilities while reducing cost and improving performance.

See the Google Cloud sketch for real-time clickstream analytics with Dataflow

Log analytics architecture

- [Video: Log replication and analytics with Dataflow](https://www.youtube.com/watch?v=Y9uAe4PeLjw)
- [Solution guide and GitHub repository: Log replication and analytics](https://github.com/GoogleCloudPlatform/dataflow-solution-guides/blob/main/use_cases/Log_replication.md)

Generate a solution

What problem are you trying to solve?

What you'll get:

*check\_small*Step-by-step guide

*check\_small*Reference architecture

*check\_small*Available pre-built solutions

This service was built with [Gemini](/products/gemini-enterprise-agent-platform). You must be 18 or older to use it. Do not enter sensitive, confidential, or personal info.

Pricing

| How Dataflow pricing works | Explore the billing and resource model for Dataflow. | |
| --- | --- | --- |
| Services and usage | Description | Pricing |
| Dataflow compute resources | Dataflow billing for compute resources includes:   - [Worker CPU and memory](https://cloud.google.com/dataflow/pricing#worker-cpu) - [Dataflow Shuffle data processed for batch workloads](https://cloud.google.com/dataflow/pricing#shuffle-pricing-details) - [Streaming Engine Compute Units](https://cloud.google.com/dataflow/pricing#streaming-compute-units) - [Streaming Engine data processed](https://cloud.google.com/dataflow/pricing#streaming-data) | Learn more on our detailed [pricing page](https://cloud.google.com/dataflow/pricing#dataflow-pricing) |
| Other Dataflow resources | [Other Dataflow resources](https://cloud.google.com/dataflow/pricing#other-details) that are billed for all jobs include Persistent Disk, GPUs, and snapshots. | Learn more on our detailed [pricing page](https://cloud.google.com/dataflow/pricing#dataflow-pricing) |
| Dataflow committed use discounts (CUDs) | Dataflow CUDs offer two levels of discounts, depending on the commitment period:   - A one-year CUD gives you a 20% discount from the on-demand rate - A three-year CUD gives you a 40% discount from the on-demand rate | Learn more about [Dataflow CUDs](https://cloud.google.com/dataflow/docs/cuds) |

Learn more about Dataflow pricing. [View all pricing details](https://cloud.google.com/dataflow/pricing).

How Dataflow pricing works

Explore the billing and resource model for Dataflow.

Dataflow compute resources

Description

Dataflow billing for compute resources includes:

- [Worker CPU and memory](https://cloud.google.com/dataflow/pricing#worker-cpu)
- [Dataflow Shuffle data processed for batch workloads](https://cloud.google.com/dataflow/pricing#shuffle-pricing-details)
- [Streaming Engine Compute Units](https://cloud.google.com/dataflow/pricing#streaming-compute-units)
- [Streaming Engine data processed](https://cloud.google.com/dataflow/pricing#streaming-data)

Pricing

Learn more on our detailed [pricing page](https://cloud.google.com/dataflow/pricing#dataflow-pricing)

Other Dataflow resources

Description

[Other Dataflow resources](https://cloud.google.com/dataflow/pricing#other-details) that are billed for all jobs include Persistent Disk, GPUs, and snapshots.

Pricing

Learn more on our detailed [pricing page](https://cloud.google.com/dataflow/pricing#dataflow-pricing)

Dataflow committed use discounts (CUDs)

Description

Dataflow CUDs offer two levels of discounts, depending on the commitment period:

- A one-year CUD gives you a 20% discount from the on-demand rate
- A three-year CUD gives you a 40% discount from the on-demand rate

Pricing

Learn more about [Dataflow CUDs](https://cloud.google.com/dataflow/docs/cuds)

Learn more about Dataflow pricing. [View all pricing details](https://cloud.google.com/dataflow/pricing).

### Pricing calculator

Estimate your monthly Dataflow costs, including region specific pricing and fees.

Estimate your costs

### Custom quote

Connect with our sales team to get a custom quote for your organization.

Request a quote

### Start your proof of concept

### New customers get $300 to try Dataflow

Try Dataflow in console

### Have a large project?

Contact sales

### How to use Dataflow

Learn more

### Pre-built Dataflow templates

Get started

### Browse Dataflow code samples

Explore now

Business Case

See why leading customers choose Dataflow

---

Namitha Vijaya Kumar, Product Owner, Google Cloud SRE at ANZ Bank

“Dataflow is helping both our batch process and real-time data processing, thereby ensuring timeliness of data is maintained in the enterprise data lake. This in turn helps downstream usage of data for analytics/decisioning and delivery of real-time notifications for our retail customers.”

Read Forrester Wave

### Related content

- [Google has been Peer-recognized as a Customer’s Choice for Event Stream Processing

  Get the report](https://cloud.google.com/resources/gartner-2023-voice-of-the-customer-for-event-stream)
- [Bringing the power of ML to the world of streaming data with Spotify

  Watch the video](https://www.youtube.com/watch?v=SGsD0K1s8cI)
- [Yahoo compares Dataflow versus self-managed Apache Flink for two streaming use cases

  Read the blog](https://cloud.google.com/blog/products/data-analytics/benchmarking-dataflow-and-apache-flink-at-yahoo)

Dataflow benefits

**Streaming ML made easy**

Turnkey capabilities to bring streaming to AI/ML: RunInference for inference, MLTransform for model training pre-processing, Enrichment for feature store lookups, and dynamic GPU support all bring reduced toil with no wasted spend for limited GPU resources.

**Optimal price-performance with robust tooling**

Dataflow offers cost-effective streaming with automated optimization for maximum performance and resource usage. It scales effortlessly to handle any workload and features AI-powered self-healing. Robust tooling helps with operations and understanding.

**Open, portable, and extensible**

Dataflow is built for open source [Apache Beam](https://beam.apache.org/) with unified batch and streaming support, making your workloads portable between clouds, on-premises, or to edge devices.

Partners & Integration

#####

#### Dataflow partners

Google Cloud partners have developed integrations with Dataflow to quickly and easily enable powerful data processing tasks of any size. [See all partners](https://cloud.google.com/find-a-partner/) to start your streaming journey today.
