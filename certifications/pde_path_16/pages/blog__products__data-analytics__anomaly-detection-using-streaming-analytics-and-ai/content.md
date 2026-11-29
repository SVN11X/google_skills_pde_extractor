# Anomaly detection using streaming analytics & AI

Origen: https://cloud.google.com/blog/products/data-analytics/anomaly-detection-using-streaming-analytics-and-ai

Data Analytics

# Anomaly detection using streaming analytics & AI

August 10, 2020

##### Masud Hasan

Solutions Architect, Google Cloud

##### Cody Irwin

Solutions Manager, Google Cloud

An organization’s ability to quickly detect and respond to anomalies is critical to success in a digitally transforming culture. Google Cloud customers can strengthen this ability by using rich [artificial intelligence and machine learning](https://cloud.google.com/products/ai/) (AI/ML) capabilities in conjunction with an enterprise-class [streaming analytics](https://cloud.google.com/solutions/stream-analytics) platform. We refer to this combination of fast data and advanced analytics as [real-time AI](https://cloud.google.com/dataflow#section-8). There are many applications for real-time AI across businesses, including anomaly detection, video analysis, and forecasting.

In this post, we walk through a real-time AI pattern for detecting anomalies in log files. By analyzing and extracting features from network logs, we helped a telecommunications (telco) customer build a streaming analytics pipeline to detect anomalies. We also discuss how you can adapt this pattern to meet your organization’s real-time needs.

**How anomaly detection can help your business**

Anomaly detection allows companies to identify, or even predict, abnormal patterns in unbounded data streams. Whether you are a large retailer identifying positive buying behaviors, a financial services provider detecting fraud, or a telco company identifying and mitigating potential threats, behavioral patterns that provide useful insights exist in your data.

**Enabling real-time anomaly detection for a security use case**

For telco customers, protecting their wireless networks from security threats is critical. By 2022, mobile data traffic is expected to reach 77.5 exabytes per month worldwide at a compound annual growth rate of 46%. This explosion of data increases the risk of attacks from unknown sources and is driving telco customers to look for new ways to detect threats, such as using machine learning techniques.

 A [signature-based pattern](https://en.wikipedia.org/wiki/Intrusion_detection_system#Signature-based) has been the primary technique used by many customers. In a signature based pattern, network traffic is investigated by comparing against repositories of signatures extracted from malicious objects. Although this technique works well for known threats, it is difficult to detect new attacks because no pattern or signature is available. In this blog, we walk through building a machine learning-based network anomaly detection solution by highlighting the following key components:

1. Generating synthetic data to simulate production volume using Dataflow and Pub/Sub.
2. Extracting features and real time prediction using Dataflow.
3. Training and normalizing data using BigQuery ML’s built-in k-means clustering model.
4. De-identifying sensitive data using Dataflow and Cloud DLP.

*Figure 1: Reference Architecture For a Real-Time Anomaly Detection Solution*

### Generating synthetic NetFlow log using Dataflow and Pub/Sub

Let's start with synthetic data generation, which maps to the Ingest/Trigger section in figure 1. For illustrative purposes, we simulated [NetFlow](https://en.wikipedia.org/wiki/NetFlow) log by using an [open source data generator pipeline](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection#test).

*Figure 2: Pipeline Publishing Synthetic NetFlow Log Data at 250k msg/sec*

In figure 2, you can see that this pipeline of simulated data is publishing data at 250k elements/sec.

### Extracting features and tokenizing sensitive data using Dataflow and Cloud DLP

We have [open sourced an anomaly detection pipeline](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection) that aggregates and ingests 150 GB of data in a 10-minute window. First, we find the subnet of the destination IP, dstSubnet. After that, to extract some basic features, we aggregate data by both destination subnets and subscriber ID. Using Apache Beam transforms, this pipeline first converts JSON messages to a [Row](https://beam.apache.org/releases/javadoc/2.22.0/org/apache/beam/sdk/values/Row.html) type and then aggregates data using the [schema](https://beam.apache.org/documentation/programming-guide/#what-is-a-schema). As you can see from the [Feature Extraction Using Beam Schema Inferring](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection#feature-extraction-using-beam-schema-inferring) snippet, you can extract sample features by using built-in Apache Beam Java SDK [aggregation](https://beam.apache.org/documentation/transforms/java/overview/) transforms, such as Min, Max and ApproximateUnique functions.

The `subscriberId` values in our dataset might contain PII, such as [IMSI numbers](https://en.wikipedia.org/wiki/International_mobile_subscriber_identity). In order to avoid storing PII as plain text to BigQuery, we used Cloud DLP to de-identify IMSI numbers. We picked [deterministic encryption](https://cloud.google.com/dlp/docs/transformations-reference#de) where data can be de-identified (or tokenized) and re-identified (or de-tokenized) using the same [CryptoKey](https://cloud.google.com/kms/docs/creating-keys). To minimize the frequency of calls to the Cloud DLP service and to fit within the limitations of [DLP message size(0.5 MB)](https://cloud.google.com/dlp/limits), we built a microbatch approach by using Apache Beam’s [state and timer API](https://beam.apache.org/documentation/programming-guide/#types-of-state). This sample [code](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection/blob/3e489146d04c64b5d2d3c1ea94ad74d4f6bfd90f/src/main/java/com/google/solutions/df/log/aggregations/common/DLPTransform.java#L114) shows how the request is buffered and emitted based on a batch size and an event time trigger. To meet concurrent requests for our data volume, we increased the default Cloud DLP API quota limit to 40,000 API calls per minute.

*Figure 3: Anomaly detection pipeline in Dataflow*

### Train and normalize data using BigQuery ML

We then train and normalize data in BigQuery, as seen as the Store component in figure 1. To handle large volumes of daily data (20 TB), we used [ingestion-time partitioned tables](https://cloud.google.com/bigquery/docs/partitioned-tables#ingestion_time) and [clustering](https://cloud.google.com/bigquery/docs/clustered-tables#clustering_partitioned_tables) by the `subscriberID` and dstSubnet field. Storing data in a partitioned table allows us to quickly select training data using filters for days (e.g. 10 days) and a group of subscribers (e.g. users from organization X).

We used the [k-means clustering algorithm](https://cloud.google.com/bigquery-ml/docs/kmeans-tutorial) in BigQuery ML to train a model and create clusters. Since BigQuery ML enables training models by using standard SQL, to automate overall model creation and training processes, we used [stored procedures](https://cloud.google.com/blog/products/data-analytics/command-and-control-now-easier-in-bigquery-with-scripting-and-stored-procedures) and [scheduled queries](https://cloud.google.com/bigquery/docs/scheduling-queries). We were able to [create a k-means clustering model](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection#create-a-k-means-model-using-bq-ml) in less than 15 minutes for a terabyte-scale dataset. After experimenting with multiple cluster sizes, our model evaluation suggested that we used four. Next, we [normalized the data](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection#normalize-data-using-bq-store-procedure) by finding a normalized distance for each cluster.

### Realtime outlier detection using Dataflow

The final step in our journey is to detect outliers, which is step 4 in the reference architecture in figure 1. To detect outliers in real-time, we extended the same pipeline used for feature extraction. First, we feed the normalized data to the pipeline as a [side input](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection/blob/3e489146d04c64b5d2d3c1ea94ad74d4f6bfd90f/src/main/java/com/google/solutions/df/log/aggregations/SecureLogAggregationPipeline.java#L64). Now that we have normalized our data available from the pipeline, we find the nearest centroid by calculating the distance between the centroid and input vector. Lastly, to find outliers, we calculate how far the input vector is from the nearest centroid. If the distance is three standard deviations above the mean, as indicated in this [diagram](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection#find-the-outliers), we output those data points as outliers in a BigQuery table.

To test if our model can successfully detect an anomaly, we manually published an outlier message. For the subscriber ID ‘000000000000000’, we used a higher number of transmission, 150000 bytes, and receiving, 40000 bytes, than the usual volumes.

We then query the outlier table in BigQuery and we can see that subscriber ID is stored in a [de-identified format](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection#dlp-integration), as expected, because of the chosen Cloud DLP transformation. To retrieve our original data in a secure Pub/Sub subscription, we use this [data re-identification pipeline](https://github.com/GoogleCloudPlatform/dlp-dataflow-deidentification#reidentification-from-bigquery). As shown in [figure](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection/blob/master/diagram/sub_id-reid.png), our original outlier subscriber ID (00000000000000000) is successfully re-identified.

### Insights applied

The insights identified in an advanced, real-time pipeline are only as good as the improvement they enable within an organization. To make these insights actionable, you can enable dashboards for data storytelling, alerts for exception-based management, and actions for process streamlining or automatic mitigation. For anomaly detection, the anomalies identified can be immediately available in [Looker](https://cloud.google.com/looker) as dashboard visualizations or used to trigger an alert or action when an anomalous condition is met. In the case of anomaly detection, you can use an action to create a ticket in a ticketing system for additional investigation and tracking.

*Figure 4: Looker dashboard to monitor outliers and take actions*

### Summary

Real-time AI solutions have the biggest impact when approached with the end-goal in mind (*How will this help us meet our business goals?*) and the flexibility to adapt as needs change (*How do we quickly evolve as our goals, learnings, and environment change?*). Whether you are a security team looking to better identify the unknown or a retailer hoping to better spot positive buying trends, Google Cloud has the tools required to turn that business need into a solution.

In this blog, we showed you how you can build a secure, real-time anomaly detection solution using Dataflow, BigQuery ML and Cloud DLP. Although finding anomalies using well-defined probability distribution may not be completely accurate to solve adversarial use cases, it’s important to perform further analysis to confidently identify any security risks. If you’d like to give it a try, you can refer to this [github repo](https://github.com/GoogleCloudPlatform/df-ml-anomaly-detection) for a reference implementation.

Posted in

- [Data Analytics](https://cloud.google.com/blog/products/data-analytics)
- [Google Cloud](https://cloud.google.com/blog/products/gcp)

##### Related articles

[Data Analytics

### What’s new with Google Data Cloud

By The Google Cloud Data Analytics, BI, and Database teams • 19-minute read](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)

[Data Analytics

### Grounding agents in one context graph connecting semantic models you already trust

By Maggy Hu • 5-minute read](https://cloud.google.com/blog/products/data-analytics/expanded-semantic-model-support-in-knowledge-catalog)

[Data Analytics

### Querying Databricks Apache Iceberg Tables with the borderless Lakehouse

By Pramod Niralakeri • 5-minute read](https://cloud.google.com/blog/products/data-analytics/querying-databricks-iceberg-tables-with-google-clouds-lakehouse)

[Data Analytics

### Securely connecting Gemini Enterprise to Snowflake data

By Pankaj Bajpai • 6-minute read](https://cloud.google.com/blog/products/data-analytics/bridge-gemini-enterprise-and-snowflake-with-google-adk)
