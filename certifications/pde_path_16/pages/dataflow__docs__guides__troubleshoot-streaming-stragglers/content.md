# Troubleshoot stragglers in streaming jobs Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/dataflow/docs/guides/troubleshoot-streaming-stragglers

- On this page
- [View streaming stragglers in the Google Cloud console](#view-stragglers)
  - [View stragglers by stage progress](#stragglers-by-stage-progress)
  - [View stragglers by stage workflow](#stragglers-by-stage-workflow)
- [Troubleshoot streaming stragglers](#troubleshoot-stream-stagglers)
- [What's next](#whats-next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Cloud Dataflow](https://docs.cloud.google.com/dataflow/docs)
- [Guides](https://docs.cloud.google.com/dataflow/docs/overview)


# Troubleshoot stragglers in streaming jobs Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [View streaming stragglers in the Google Cloud console](#view-stragglers)
  - [View stragglers by stage progress](#stragglers-by-stage-progress)
  - [View stragglers by stage workflow](#stragglers-by-stage-workflow)
- [Troubleshoot streaming stragglers](#troubleshoot-stream-stagglers)
- [What's next](#whats-next)

For streaming pipelines, a *straggler* is defined as a work item with the
following characteristics:

- It prevents the
  [watermark](/dataflow/docs/concepts/beam-programming-model#advanced_concepts)
  from advancing for a significant length of time (on the order of minutes).
- It processes for a long time relative to other work items in the same stage.

Stragglers hold back the watermark and add latency to the job. If the lag is
acceptable for your use case, then you don't need to take any action. If you
want to reduce a job's latency, start by addressing any stragglers.

**Note:** For information about troubleshooting stragglers in batch jobs, see
[Troubleshoot stragglers in batch
jobs](/dataflow/docs/guides/troubleshoot-batch-stragglers).

## View streaming stragglers in the Google Cloud console

After you start a Dataflow job, you can use the Google Cloud console
to view any detected stragglers.

You can view streaming stragglers in the [stage progress
view](/dataflow/docs/concepts/execution-details#stage_progress_for_streaming_jobs)
or the [stage workflow
view](/dataflow/docs/concepts/execution-details#stage_workflow).

### View stragglers by stage progress

To view stragglers by stage progress:

1. In the Google Cloud console, go to the Dataflow **Jobs**
   page.

   [Go to Jobs](https://console.cloud.google.com/dataflow/jobs)
2. Click the name of the job.
3. In the **Job details** page, click the **Execution details** tab.
4. In the **Graph view** list, select **Stage progress**. The progress graph
   shows aggregated counts of all stragglers detected within each stage.
5. To see details for a stage, hold the pointer over the bar for the stage. The
   details pane includes a link to the worker logs. Clicking this link opens
   Cloud Logging scoped to the worker and the time range when the straggler
   was detected.

### View stragglers by stage workflow

To view stragglers by stage workflow:

1. In the Google Cloud console, go to the Dataflow **Jobs**
   page.

   Go to [Jobs](https://console.cloud.google.com/dataflow/jobs)
2. Click the name of the job.
3. In the job details page, click the **Execution details** tab.
4. In the **Graph view** list, select **Stage workflow**. The stage workflow
   shows the execution stages of the job, represented as a workflow graph.

## Troubleshoot streaming stragglers

If a straggler is detected, it means that an operation in your pipeline has
been running for an unusually long time.

To troubleshoot the issue, first check whether
[Dataflow insights](/dataflow/docs/guides/using-dataflow-insights)
pinpoints any issues.

If you still can't determine the cause, check the worker logs for the stage that
reported the straggler. To see the relevant worker logs, view the
[straggler details](#view_stragglers_by_stage_progress) in the stage progress.
Then click the link for the worker. This link opens Cloud Logging, scoped to
the worker and the time range when the straggler was detected. Look for problems
that might be slowing down the stage, such as:

- Bugs in `DoFn` code or
  [stuck `DoFns`](/dataflow/docs/guides/common-errors#processing-stuck). Look
  for stack traces in the logs, near the timestamp when the straggler was
  detected.
- Calls to external services that take a long time to complete. To mitigate this
  issue,
  [batch calls to external services](/dataflow/docs/tutorials/ecommerce-java#micro-batch-calls)
  and set timeouts on RPCs.
- Quota limits in sinks. If your pipeline outputs to a Google Cloud
  service, you might be able to raise the quota. For more information, see
  the [Cloud Quotas documentation](/docs/quotas/overview). Also, consult the documentation for the
  particular service for optimization strategies, as well as the documentation
  for the
  [I/O Connector](https://beam.apache.org/documentation/io/connectors/).
- `DoFns` that perform large read or write operations on persistent state.
  Consider refactoring your code to perform smaller reads or writes on
  persistent state.

You can also use the
[**Side info**](/dataflow/docs/concepts/execution-details#stage-info)
panel to find the slowest steps in the stage. One of these steps might be
causing the straggler. Click on the step name to view the worker logs for that
step.

After you determine the cause,
[update your pipeline](/dataflow/docs/guides/updating-a-pipeline) with new
code and monitor the result.

## What's next

- Learn to use the
  [Dataflow monitoring interface](/dataflow/docs/guides/using-monitoring-intf).
- Understand the
  [**Execution details**](/dataflow/docs/concepts/execution-details) tab in the
  monitoring interface.

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-26 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-26 UTC."],[],[]]
