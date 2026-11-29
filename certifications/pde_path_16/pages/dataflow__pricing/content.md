# Dataflow pricing

Origen: https://cloud.google.com/dataflow/pricing

## Dataflow pricing

This page describes pricing for Dataflow. To see the pricing for other products, read the [Pricing documentation](https://cloud.google.com/pricing/list).

To learn how you can save 40% with a three-year commitment or 20% with a one-year commitment, review our [committed use discounts (CUDs)](https://cloud.google.com/dataflow/docs/cuds) page.

### Overview

Dataflow usage is billed for resources that your jobs use. Depending on the pricing model that you use, resources are measured and billed differently.

|  |  |
| --- | --- |
| [Dataflow compute resources](/dataflow/pricing#dataflow-compute-resources) | [Dataflow Prime compute resources](/dataflow/pricing#dataflow-prime-compute-resource-pricing) |
| - Worker vCPU and memory (batch, streaming, and FlexRS) - Dataflow Shuffle data processed (batch and FlexRS) - [Streaming Engine Compute Units](/dataflow/pricing#streaming-engine-compute-units) or [legacy Streaming Engine data processed](/dataflow/pricing#streaming-engine-data-processed-legacy) (streaming only) | Data Compute Units (DCUs)  (batch and streaming) |

[Other Dataflow resources](/dataflow/pricing#other-dataflow-resources) that are billed for all jobs include Persistent Disk, GPUs, and snapshots.

[Resources from other services](/dataflow/pricing#non-dataflow-resources) might be used for the Dataflow job. Services that are used with Dataflow might include BigQuery, Pub/Sub, Cloud Storage, and Cloud Logging, among others.

Although the rate for pricing is based on the hour, Dataflow usage is billed in **per second** increments, on a per job basis. Usage is stated in hours in order to apply hourly pricing to second-by-second use. For example, 30 minutes is 0.5 hours. Workers and jobs might consume resources as described in the following sections.

Future releases of Dataflow might have different service charges or bundling of related services.

### Dataflow compute resources

Dataflow billing for compute resources includes the following components:

- [Worker vCPU and memory](/dataflow/pricing#worker-vcpu-and-memory)
- [Dataflow Shuffle data processed for batch workloads](/dataflow/pricing#dataflow-shuffle-data-processed)
- [Streaming Engine Compute Units](/dataflow/pricing#streaming-engine-compute-units)
- [Streaming Engine data processed](/dataflow/pricing#streaming-engine-data-processed-legacy)

For more information about the available regions and their zones, see the Compute Engine [Regions and Zones](https://cloud.google.com/compute/docs/regions-zones) page.

### Worker vCPU and memory

Each Dataflow job uses at least one Dataflow worker. The Dataflow service provides two worker types: batch and streaming. Batch and streaming workers have separate service charges.

Dataflow workers consume the following resources, each billed on a per second basis:

- vCPU
- Memory

Batch and streaming workers are specialized resources that use Compute Engine. However, a Dataflow job does not emit Compute Engine billing for Compute Engine resources managed by the Dataflow service. Instead, Dataflow service charges encompass the use of these Compute Engine resources.

You can override the default worker count for a job. If you are using [autoscaling](https://docs.cloud.google.com/dataflow/docs/horizontal-autoscaling), you can specify the maximum number of workers to allocate to a job. Workers and respective resources are added and removed automatically based on autoscaling actuation.

In addition, you can use [pipeline options](https://docs.cloud.google.com/dataflow/docs/guides/setting-pipeline-options) to override the default resource settings, such as machine type, disk type, and disk size, that are allocated to each worker and that use GPUs.

### FlexRS

Dataflow provides an option with discounted vCPU and memory pricing for batch processing. Flexible Resource Scheduling (FlexRS) combines regular and preemptible VMs in a single Dataflow worker pool, giving users access to cheaper processing resources. FlexRS also delays the execution of a batch Dataflow job within a 6-hour window to identify the best point in time to start the job based on available resources.

Although Dataflow uses a combination of workers to execute a FlexRS job, you are billed a uniform discounted rate of about 40% on vCPU and memory cost compared to regular Dataflow prices, regardless of the worker type. You instruct Dataflow to use FlexRS for your autoscaled batch pipelines by specifying the [FlexRS parameter](https://cloud.google.com/dataflow/docs/guides/flexrs#enabling_flexrs).

### Dataflow Shuffle data processed

For batch pipelines, Dataflow provides a highly scalable feature, Dataflow Shuffle, that shuffles data outside of workers. For more information, see [Dataflow Shuffle](https://cloud.google.com/dataflow/docs/shuffle-for-batch).

Dataflow Shuffle charges by the volume of data processed during shuffle.

### Streaming Engine pricing

For streaming pipelines, the Dataflow Streaming Engine moves streaming shuffle and state processing out of the worker VMs and into the Dataflow service backend. For more information, see [Streaming Engine](https://cloud.google.com/dataflow/docs/streaming-engine).

### Streaming Engine Compute Units

With resource-based billing, Streaming Engine resources are measured in Streaming Engine Compute Units. Dataflow meters the Streaming Engine resources that each job uses and then bills based on the total resources that are used by that job. To enable resource-based billing for your job, see [Use resource-based billing](https://cloud.google.com/dataflow/docs/streaming-engine#compute-unit-pricing). When you use resource-based billing, existing discounts are automatically applied.

When you use Dataflow Prime with resource-based billing, you're billed based on the total resources that each job uses, but the [Data Compute Unit (DCU)](/dataflow/pricing#dataflow-prime-compute-resource-pricing) SKU is used instead of the Streaming Engine Compute Unit SKU.

### Streaming Engine data processed (legacy)

Dataflow continues to support the legacy data-processed billing. Unless you [enable resource-based billing](https://cloud.google.com/dataflow/docs/streaming-engine#compute-unit-pricing), jobs are billed by using data-processed billing.

Streaming Engine data-processed billing measures usage by the volume of streaming data processed, which depends on the following factors:

- The volume of data ingested into your streaming pipeline
- The complexity of the pipeline
- The number of pipeline stages with shuffle operation or with [stateful DoFns](https://beam.apache.org/blog/stateful-processing/)

Examples of what counts as a byte processed include the following items:

- Input flows from data sources
- Flows of data from one fused pipeline stage to another fused stage
- Flows of data persisted in user-defined state or used for windowing
- Output messages to data sinks, such as to Pub/Sub or BigQuery

## Dataflow compute resources

### Dataflow compute resource pricing - Batch

The following table contains pricing details for worker resources and Shuffle data processed for Batch.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Job type | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| vCPU | $0.056 / 1 hour |
| Memory | $0.003557 / 1 gibibyte hour |
| Data Processed during shuffle | $0.011 / 1 gibibyte |

Batch worker defaults: 1 vCPU, 3.75 GB memory, 250 GB Persistent Disk if not using Dataflow Shuffle, 25 GB Persistent Disk if using Dataflow Shuffle

### Dataflow compute resource pricing - FlexRS

The following table contains pricing details for worker resources and Shuffle data processed for FlexRS jobs.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Resource | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| vCPU | $0.0336 / 1 hour |
| Memory | $0.0021342 / 1 gibibyte hour |
| Data Processed during shuffle | $0.011 / 1 gibibyte |

FlexRS worker defaults: 2 vCPU, 7.50 GB memory, 25 GB Persistent Disk per worker, with a minimum of two workers

### Dataflow compute resource pricing - streaming

The following table contains pricing details for worker resources, Streaming Engine data processed (legacy), and Streaming Engine Compute Units for streaming jobs.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Resource | Default (USD) \* Consumption model ID: 7754-699E-0EBF | Dataflow CUD - 1 Year\* (USD) Consumption model ID: 75D9-38E7-870F | Dataflow CUD - 3 Year\* (USD) Consumption model ID: 9E06-4EF0-37D8 |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| vCPU | $0.069 / 1 hour | $0.0552 / 1 hour | $0.0414 / 1 hour |
| Memory | $0.003557 / 1 gibibyte hour | $0.0028456 / 1 gibibyte hour | $0.0021342 / 1 gibibyte hour |
| Data processed during shuffle | $0.018 / 1 gibibyte | $0.0144 / 1 gibibyte | $0.0108 / 1 gibibyte |
| Streaming Engine | $0.089 / 1 count | $0.0712 / 1 count | $0.0534 / 1 count |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

3Streaming worker defaults: 4 vCPU, 15 GB memory, 400 GB Persistent Disk if not using Streaming Engine, 30 GB Persistent Disk if using Streaming Engine. The Dataflow service is currently limited to 15 persistent disks per worker instance when running a streaming job. A 1:1 ratio between workers and disks is the minimum resource allotment.

4Dataflow Shuffle pricing is based on volume adjustments applied to the amount of data processed during read and write operations while shuffling your dataset. For more information, see [Dataflow Shuffle pricing details](https://cloud.google.com/dataflow/pricing#shuffle-pricing-details). Dataflow Shuffle pricing is not applicable to Streaming Engine jobs that use resource-based billing.

5Streaming Engine Compute Units: for streaming jobs that use Streaming Engine and the resource-based billing model. These jobs are not billed for data processed during shuffle.

### Volume adjustments for Dataflow Shuffle data processed

Charges are calculated per Dataflow job through volume adjustments applied to the total amount of [data processed during Dataflow Shuffle](/dataflow/pricing#other-dataflow-resources) operations. Your actual bill for the Dataflow Shuffle data processed is equivalent to being charged full price for a smaller amount of data than the amount processed by a Dataflow job. This difference results in the **billable shuffle data processed** metric being smaller than the **total shuffle data processed** metric.

The following table explains how these adjustments are applied:

| Dataflow Shuffle data processed | Billing adjustment |
| --- | --- |
|  |  |
| --- | --- |
| First 250 GiB | 75% reduction |
| Next 4870 GiB | 50% reduction |
| Remaining data over 5120 GiB (5 TiB) | none |

For example, if your pipeline results in 1024 GiB (1 TiB) of total Dataflow Shuffle data processed, the billable amount is calculated as follows:

250 GiB \* 25% + 774 GiB \* 50% = 449.5 GiB \* regional Dataflow Shuffle data processing rate

If your pipeline results in 10240 GiB (10 TiB) of total Dataflow Shuffle data processed, the billable amount of data is:

250 GiB \* 25% + 4870 GiB \* 50% + 5120 GiB = 7617.5 GiB

## Dataflow Prime compute resource pricing

[Dataflow Prime](https://cloud.google.com/dataflow/docs/guides/enable-dataflow-prime) is a data processing platform that builds on Dataflow to bring improvements in resource utilization and distributed diagnostics.

Compute resources used by a Dataflow Prime job are priced by the number of Data Compute Units (DCUs). DCUs represent the computing resources that are allocated to run your pipeline. [Other Dataflow resources](https://cloud.google.com/dataflow/pricing#other-details) used by Dataflow Prime jobs, such as Persistent Disk, GPUs, and snapshots, are billed separately.

For more information about the available regions and their zones, see the Compute Engine [Regions and Zones](https://cloud.google.com/compute/docs/regions-zones) page.

### Data Compute Unit

A Data Compute Unit (DCU) is a Dataflow usage metering unit that tracks the number of compute resources consumed by your jobs. Resources tracked by DCUs include vCPU, memory, Dataflow Shuffle data processed (for batch jobs), and Streaming Engine data processed (for streaming jobs). Jobs that consume more resources have more DCU usage compared to jobs that consume fewer resources. One DCU is comparable to the resources used by a Dataflow job that runs for one hour on a 1 vCPU 4GB worker.

### Data Compute Unit billing

You're billed for the total number of DCUs consumed by your job. The price of a single DCU varies based on whether you have a batch job or a streaming job. When you use Dataflow Prime with [resource-based billing](https://cloud.google.com/dataflow/docs/streaming-engine#pricing), you're billed based on total resources used instead of bytes process.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Job Type | Data Compute Units (USD) \* Consumption model ID: 7754-699E-0EBF | Dataflow CUD - 1 Year\* (USD) Consumption model ID: 75D9-38E7-870F | Dataflow CUD - 3 Year\* (USD) Consumption model ID: 9E06-4EF0-37D8 |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| Batch | $0.06 / 1 count | - | - |
| Streaming | $0.089 / 1 count | $0.0712 / 1 count | $0.0534 / 1 count |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### Optimize Data Compute Unit usage

You can't set the number of DCUs for your jobs. DCUs are counted by Dataflow Prime. However, you can reduce the number of DCUs consumed by managing the following aspects of your job:

- Reducing memory consumption
- Reducing the amount of data processed in shuffling steps by using filters, combiners, and efficient coders

To identify these optimizations, use the [Dataflow monitoring interface](https://cloud.google.com/dataflow/docs/guides/using-monitoring-intf) and the [execution details interface](https://cloud.google.com/dataflow/docs/concepts/execution-details).

### 

### How is Dataflow Prime pricing different from Dataflow pricing?

In Dataflow, you are charged for the disparate resources your jobs consume, such as vCPUs, memory, Persistent Disk, and the amount of data processed by Dataflow Shuffle or Streaming Engine.

Data Compute Units consolidate all of the resources except for storage into a single metering unit. You're billed for Persistent Disk resources and for the number of DCUs consumed based on the job type, batch or streaming. For more information, see [Using Dataflow Prime](https://cloud.google.com/dataflow/docs/guides/enable-dataflow-prime).

### 

### What happens to my existing jobs that use the Dataflow pricing model?

Your existing batch and streaming jobs continue to be billed using the Dataflow model. When you update your jobs to [use Dataflow Prime](https://cloud.google.com/dataflow/docs/guides/enable-dataflow-prime), the jobs will then use the Dataflow Prime pricing model, where they are billed for the Persistent Disk resources and for the DCUs consumed.

## Other Dataflow resources

Storage, GPUs, snapshots, and other resources are billed the same way for Dataflow and Dataflow Prime.

**Storage resource pricing**

Storage resources are billed at the same rate for streaming, batch, and FlexRS jobs. You can use [pipeline options](https://cloud.google.com/dataflow/docs/reference/pipeline-options#worker-level_options) to change the default disk size or disk type. You are billed a monthly rate for consumption of Hyperdisk Balanced provisioned IOPS and provisioned throughput (in MBps) in excess of the baseline values of 3,000 IOPS and 140 MBps throughput per month. Dataflow Prime bills the Persistent Disk separately based on the pricing in the following table.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Item | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Storage - Standard Persistent Disk | $0.000054 / 1 gibibyte hour |
| Storage - SSD Persistent Disk | $0.000298 / 1 gibibyte hour |
| Storage - Hyperdisk Balanced provisioned space | $0.000109589 / 1 gibibyte hour |
| Storage - Hyperdisk Balanced provisioned IOPS | $0.000006849 / 1 hour |
| Storage - Hyperdisk Balanced provisioned throughput | $0.000054795 / 1 hour |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

The Dataflow service is currently limited to 15 persistent disks per worker instance when running a streaming job. Each persistent disk is local to an individual Compute Engine virtual machine. A 1:1 ratio between workers and disks is the minimum resource allotment.

Jobs using [Streaming Engine](https://cloud.google.com/dataflow/docs/streaming-engine) use 30 GB boot disks. Jobs using [Dataflow Shuffle](https://cloud.google.com/dataflow/docs/shuffle-for-batch) use 25 GB boot disks. For jobs that are not using these offerings, the default size of each persistent disk is 250 GB in batch mode and 400 GB in streaming mode.

Compute Engine usage is based on the average number of workers, whereas Persistent Disk usage is based on the exact value of --maxNumWorkers. Persistent Disks are redistributed such that each worker has an equal number of attached disks.

**GPU resource pricing**

GPU resources are billed at the same rate for streaming and batch jobs. GPU workers also incur [vCPU and memory charges](/dataflow/pricing#worker-vcpu-and-memory) for batch and streaming jobs. FlexRS does not currently support GPUs. For information about available regions and zones for GPUs, see [GPU regions and zones availability](https://cloud.google.com/compute/docs/gpus/gpu-regions-zones) in the Compute Engine documentation.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Item | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| NVIDIA® Tesla® P100 GPU | $1.752 / 1 hour |
| NVIDIA® Tesla® V100 GPU | $2.976 / 1 hour |
| NVIDIA® Tesla® T4 GPU | $0.42 / 1 hour |
| NVIDIA® Tesla® P4 GPU | $0.72 / 1 hour |
| NVIDIA® Tesla® L4 GPU | $0.672048 / 1 hour |
| NVIDIA® Tesla® A100 (40 GB) GPU | $3.72 / 1 hour |
| NVIDIA® Tesla® A100 (80 GB) GPU | $4.713696 / 1 hour |
| NVIDIA ® Tesla ® H100 GPU | $11.7558607 / 1 hour |
| NVIDIA ® Tesla ® H100 Mega GPU | $12.4131309 / 1 hour |
| NVIDIA ® Tesla ® RTX PRO 6000 | $1.315 / 1 hour |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

### TPU resource pricing

TPU resources are billed at the same rate for streaming and batch jobs. As Dataflow pricing for TPUs includes the cost for the TPUs, vCPU, and memory, TPU workers do not incur separate vCPU and memory charges in Dataflow. Also, FlexRS does not currently support TPUs. For information about available regions and zones for TPUs, see [TPU regions and zones](https://cloud.google.com/tpu/docs/regions-zones#us) in the Compute Engine documentation. To use TPUs in Dataflow, please reach out to your account team.

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Item | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| TPU V5E | $1.44 / 1 hour |
| TPU V5P | $5.04 / 1 hour |
| TPU V6E | $3.24 / 1 hour |

### Management premiums for GPU/TPU reservations

When you use [specifically targeted](https://cloud.google.com/compute/docs/instances/reservations-overview#how-reservations-work) Compute Engine GPU or TPU reservations with Dataflow, you're billed according to Compute Engine Pricing, including any applicable committed use discounts (CUDs). You’re also billed a management premium for compute resources consumed in Dataflow. For more details, see [Use Compute Engine reservations with Dataflow](https://cloud.google.com/dataflow/docs/guides/compute-engine-reservations#:~:text=Reserved%20Compute%20Engine%20VMs%20are,Compute%20Engine%20committed%20use%20discounts.).

Below is a table containing the management premiums for compute resources consumed while using Compute Engine GPU or TPU reservations in Dataflow. Please note that [Dataflow Streaming Committed Use Discounts (CUDs)](https://cloud.google.com/dataflow/docs/cuds) only apply to the vCPU and memory management premiums for streaming jobs.

### Management premiums for GPU/TPU reservations - streaming

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

Show discount options

| Resource | Price (USD) \* Consumption model ID: 7754-699E-0EBF | Dataflow CUD - 1 Year\* (USD) Consumption model ID: 75D9-38E7-870F | Dataflow CUD - 3 Year\* (USD) Consumption model ID: 9E06-4EF0-37D8 |
| --- | --- | --- | --- |
|  |  |  |  |
| --- | --- | --- | --- |
| vCPU Premium | $0.0178405 / 1 hour | $0.0142724 / 1 hour | $0.0107043 / 1 hour |
| Memory Premium | $0.0020901 / 1 gibibyte hour | $0.00167208 / 1 gibibyte hour | $0.00125406 / 1 gibibyte hour |

\* Each consumption model has a unique ID. You may need to opt-in to be eligible for consumption model discounts. Click [here](https://cloud.google.com/docs/cuds-multiprice#how-to-opt-in) to learn more.

### Management premiums for GPU/TPU reservations - batch, GPU & TPU

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Resource | Price (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Batch vCPU Premium | $0.0111508 / 1 hour |
| Batch Memory Premium | $0.0013063 / 1 gibibyte hour |
| V100 GPU Premium | $0.496 / 1 hour |
| P100 GPU Premium | $0.292 / 1 hour |
| T4 GPU Premium | $0.07 / 1 hour |
| L4 GPU Premium | $0.112008 / 1 hour |
| RTX PRO 6000 Premium | $0.219 / 1 hour |
| A100 40GB GPU Premium | $0.5867816 / 1 hour |
| A100 80GB GPU Premium | $0.785616 / 1 hour |
| H100 GPU Premium | $1.9593101 / 1 hour |
| H100 Mega GPU Premium | $2.0688551 / 1 hour |
| TPU V5E Premium | $0.24 / 1 hour |
| TPU V5P Premium | $0.84 / 1 hour |
| TPU V6E Premium | $0.54 / 1 hour |

### Snapshots

To help you manage the reliability of your streaming pipelines, you can use snapshots to save and restore your pipeline state. Snapshot usage is billed by the volume of data stored, which depends on the following factors:

- The volume of data ingested into your streaming pipeline
- Your windowing logic
- The number of pipeline stages

You can take a snapshot of your streaming job using the Dataflow console or the Google Cloud CLI. There is no additional charge for creating a job from your snapshot to restore your pipeline's state. For more information, see [Using Dataflow snapshots](https://cloud.google.com/dataflow/docs/guides/using-snapshots).

#### Snapshot pricing

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Kuala Lumpur (asia-southeast4)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Item | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| Storage | $0.000205479 / 1 gibibyte hour |

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

**Shuffle Data Archived**

Dataflow’s pause on failure feature allows you to pause the execution of batch jobs, address issues that are external to the pipeline, and resume processing without losing completed work. For more information, see [Pause a Dataflow job on failure](https://docs.cloud.google.com/dataflow/docs/guides/pause-job).

Paused Dataflow batch jobs use archived Shuffle data to save and restore your pipeline state. Shuffle data archived depends on the following factors:

- The volume of data archived.
- The duration for which the job is paused.

**Shuffle Data Archived pricing**

Iowa (us-central1)

- Johannesburg (africa-south1)
- Taiwan (asia-east1)
- Hong Kong (asia-east2)
- Tokyo (asia-northeast1)
- Osaka (asia-northeast2)
- Seoul (asia-northeast3)
- Mumbai (asia-south1)
- Delhi (asia-south2)
- Singapore (asia-southeast1)
- Jakarta (asia-southeast2)
- Bangkok (asia-southeast3)
- Sydney (australia-southeast1)
- Melbourne (australia-southeast2)
- Warsaw (europe-central2)
- Finland (europe-north1)
- Stockholm (europe-north2)
- Madrid (europe-southwest1)
- Belgium (europe-west1)
- Berlin (europe-west10)
- Turin (europe-west12)
- London (europe-west2)
- Frankfurt (europe-west3)
- Netherlands (europe-west4)
- Galaxy Frankfurt (europe-west5)
- Zurich (europe-west6)
- Milan (europe-west8)
- Paris (europe-west9)
- Doha (me-central1)
- Dammam (me-central2)
- Tel Aviv (me-west1)
- Montreal (northamerica-northeast1)
- Toronto (northamerica-northeast2)
- Mexico (northamerica-south1)
- Sao Paulo (southamerica-east1)
- Santiago (southamerica-west1)
- Iowa (us-central1)
- Oklahoma (us-central2)
- South Carolina (us-east1)
- Northern Virginia (us-east4)
- Columbus (us-east5)
- Alabama (us-east7)
- Dallas (us-south1)
- Oregon (us-west1)
- Los Angeles (us-west2)
- Salt Lake City (us-west3)
- Las Vegas (us-west4)
- Phoenix (us-west8)

| Item | Price |
| --- | --- |
|  |  |
| --- | --- |
| Shuffle Data Archived | $0.000054795 / 1 gibibyte hour |

### Confidential VM

Confidential VM for Dataflow encrypts data in use on worker Compute Engine VMs. For more details, see [Confidential VM overview](https://cloud.google.com/confidential-computing/confidential-vm/docs/confidential-vm-overview).

Using Confidential VM for Dataflow incurs additional flat per-vCPU and per-GB costs.

#### Confidential VM pricing

Prices are global and do not change based on Google Cloud region.

| Item | Default (USD) |
| --- | --- |
|  |  |
| --- | --- |
| vCPU | $0.005479 / 1 hour |
| Memory | $0.0007342 / 1 gibibyte hour |

## Non-Dataflow resources

In addition to Dataflow usage, a job *might* consume the following resources, each billed at its own pricing, including but not limited to:

- [Cloud Storage](https://cloud.google.com/storage/pricing) - Dataflow jobs use Cloud Storage to store temporary files during pipeline execution. To avoid being billed for unnecessary storage costs, turn off the soft delete feature on buckets that your Dataflow jobs use for temporary storage. For more information, see [Remove a soft delete policy from a bucket](https://cloud.google.com/storage/docs/use-soft-delete#remove-soft-delete-policy).
- [Pub/Sub](https://cloud.google.com/pubsub/pricing)
- [Datastore](https://cloud.google.com/datastore#pricing)
- [Bigtable](https://cloud.google.com/bigtable/pricing)
- [BigQuery](https://cloud.google.com/bigquery/pricing)
- [VPC](https://cloud.google.com/vpc/network-pricing#ipaddress)
- [Cloud Logging](https://cloud.google.com/stackdriver/pricing) - You can route logs to other destinations or [exclude logs from ingestion](https://cloud.google.com/logging/docs/routing/overview#exclusions). For information about optimizing log volume for your Dataflow jobs, see [controlling Dataflow log volume](https://cloud.google.com/dataflow/docs/guides/logging#LogControls).

## View resource usage

You can view the total vCPU, memory, and Persistent Disk resources associated with a job in the **Job info** panel under **Resource metrics**. You can track the following metrics in the [Dataflow Monitoring Interface](https://docs.cloud.google.com/dataflow/docs/guides/using-monitoring-intf):

- Total vCPU time
- Total memory usage time
- Total Persistent Disk usage time
- Total streaming data processed
- Total shuffle data processed
- Billable shuffle data processed

You can use the **Total shuffle data processed** metric to evaluate the performance of your pipeline and the **Billable shuffle data processed** metric to determine the costs of the Dataflow job.

For Dataflow Prime, you can view the total number of DCUs consumed by a job in the **Job info** panel under **Resource metrics**.

## Pricing calculator

Use the [Google Cloud Pricing Calculator](https://cloud.google.com/products/calculator) to help you understand how your bill is calculated.

If you pay in a currency other than USD, the prices listed in your currency on [Cloud Platform SKUs](https://cloud.google.com/skus/) apply.

## What's next

- Read the [Dataflow documentation](https://cloud.google.com/dataflow/docs).
- Get started with [Dataflow](https://cloud.google.com/dataflow/docs/quickstarts).
- Try the [Pricing calculator](https://cloud.google.com/products/calculator).
- Learn about [Dataflow solutions and use cases](https://cloud.google.com/architecture?text=Dataflow).

## Request a custom quote

With Google Cloud's pay-as-you-go pricing, you only pay for the services you use. Connect with our sales team to get a custom quote for your organization.

Contact sales
