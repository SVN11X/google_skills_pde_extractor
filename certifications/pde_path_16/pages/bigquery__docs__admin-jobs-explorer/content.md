# Monitor jobs Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/admin-jobs-explorer

- On this page
- [Capabilities](#capabilities)
- [Before you begin](#before_you_begin)
  - [Required roles](#required_roles)
- [Filter jobs](#filter-jobs)
  - [View job timeline metrics](#view-metric-chart)
  - [Group jobs by resource](#group-jobs)
- [Troubleshoot job performance](#get-job-details)
  - [View job details](#view_job_details)
  - [Available query information](#available_query_information)
- [Diagnose performance regressions by comparing jobs and systems](#compare-jobs)
  - [Understand comparison analysis](#understand_comparison_analysis)
  - [Compare two jobs](#compare-two-jobs)
  - [Compare two system intervals](#compare_two_system_intervals)
- [Use agentic performance troubleshooting insights](#troubleshoot-with-ai)
  - [Troubleshoot performance in chat](#troubleshoot_performance_in_chat)
- [Pricing](#pricing)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Capabilities](#capabilities)
- [Before you begin](#before_you_begin)
  - [Required roles](#required_roles)
- [Filter jobs](#filter-jobs)
  - [View job timeline metrics](#view-metric-chart)
  - [Group jobs by resource](#group-jobs)
- [Troubleshoot job performance](#get-job-details)
  - [View job details](#view_job_details)
  - [Available query information](#available_query_information)
- [Diagnose performance regressions by comparing jobs and systems](#compare-jobs)
  - [Understand comparison analysis](#understand_comparison_analysis)
  - [Compare two jobs](#compare-two-jobs)
  - [Compare two system intervals](#compare_two_system_intervals)
- [Use agentic performance troubleshooting insights](#troubleshoot-with-ai)
  - [Troubleshoot performance in chat](#troubleshoot_performance_in_chat)
- [Pricing](#pricing)
- [What's next](#whats_next)

# Monitor jobs Stay organized with collections Save and categorize content based on your preferences.

The BigQuery administrative jobs explorer in the Google Cloud console
lets you monitor, filter, and troubleshoot jobs across your organization
without writing manual `INFORMATION_SCHEMA` queries. You can track execution
trends, compare job performance, and inspect query metrics such as slot usage,
duration, and execution graphs to resolve bottlenecks.

To monitor capacity, slot commitments, and long-term reservation utilization
across your organization, see
[Monitor health and resource utilization](/bigquery/docs/admin-resource-charts).

## Capabilities

With the jobs explorer, you can do the following:

- **Filter and identify jobs**: search for specific queries across your
  organization by [applying filters](#filter-jobs) based on criteria such as
  job status, duration, owner, or slot usage.
- **Analyze timeline metrics**: track job execution trends and concurrency
  over time with the [metric chart](#view-metric-chart).
- **Aggregate jobs by resource**: [group jobs](#group-jobs) by owner, project,
  or reservation to view summary statistics and drill down into filtered
  tables.
- **Troubleshoot jobs**: select individual jobs to view their query execution
  graphs, SQL text, and execution history on the [**Job
  details**](#view_job_details) page ([Preview](https://cloud.google.com/products#product-launch-stages)).
- **Compare performance**: [compare jobs](#compare-jobs) ([Preview](https://cloud.google.com/products#product-launch-stages)) to highlight significant metric differences
  and address potential performance issues.
- **Get AI assistance**: [use Gemini Code Assist to troubleshoot
  jobs explorer](#troubleshoot-with-ai) ([Preview](https://cloud.google.com/products#product-launch-stages)) to analyze job statistics or explain
  slow-running queries.

BigQuery provides the job details and insights from the
following `INFORMATION_SCHEMA` views:

- [`INFORMATION_SCHEMA.JOBS_BY_PROJECT`](/bigquery/docs/information-schema-jobs)
- [`INFORMATION_SCHEMA.JOBS_BY_ORGANIZATION`](/bigquery/docs/information-schema-jobs-by-organization)
- [`INFORMATION_SCHEMA.JOBS_BY_USER`](/bigquery/docs/information-schema-jobs-by-user)

**Note:** If you use organization restrictions, see
[Enable access to Google-owned resources](/resource-manager/docs/organization-restrictions/additional-considerations#google-owned-resources).

## Before you begin

To use Gemini Code Assist to [troubleshoot jobs in
BigQuery (Preview)](#troubleshoot-with-ai),
see [Set up Gemini Code Assist](/cloud-assist/set-up-gemini)
to enable the API and give the required roles for it.

### Required roles

To get the permissions that
you need to use the jobs explorer to monitor jobs,
ask your administrator to grant you the
following IAM roles:

- View jobs at the project level:
  [BigQuery Resource Viewer](/iam/docs/roles-permissions/bigquery#bigquery.resourceViewer)  (`roles/bigquery.resourceViewer`)
  on the project
- View jobs at the organization level:
  [BigQuery Resource Viewer](/iam/docs/roles-permissions/bigquery#bigquery.resourceViewer)  (`roles/bigquery.resourceViewer`)
  on the organization
- View job details:
  [BigQuery Resource Viewer](/iam/docs/roles-permissions/bigquery#bigquery.resourceViewer)  (`roles/bigquery.resourceViewer`)
  on the project where the queries were run
- View system-level details:
  [BigQuery Resource Viewer](/iam/docs/roles-permissions/bigquery#bigquery.resourceViewer)  (`roles/bigquery.resourceViewer`)
  on the administration project

For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

These predefined roles contain
the permissions required to use the jobs explorer to monitor jobs. To see the exact permissions that are
required, expand the **Required permissions** section:

#### Required permissions

The following permissions are required to use the jobs explorer to monitor jobs:

- View jobs at the project level:
  `bigquery.jobs.listAll`
  on the project
- View jobs at the organization level:
  `bigquery.jobs.listAll`
  on the organization

You might also be able to get
these permissions
with [custom roles](/iam/docs/creating-custom-roles) or
other [predefined roles](/iam/docs/roles-overview#predefined).

**Note:** The organization view is only available if you have defined Google Cloud
organizations.

To use Gemini Code Assist to troubleshoot jobs, see additional
[IAM requirements for using Gemini Code Assist](/cloud-assist/iam-requirements).

## Filter jobs

To filter jobs for queries that are contained in the
`INFORMATION_SCHEMA.JOBS*` views, do the following:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the navigation menu, click **Jobs explorer**.
3. On the **Jobs explorer** page, in the **Location** field, select the location
   for which you want to view the jobs.
4. In the **Filters** pane, apply optional filters, as needed. If this pane
   isn't visible, click
   insert\_chart **Show filters**.

   The following filters are available:

   - **Job scope**: filters jobs by their visibility level—for example,
     the current project, organization, and your jobs. You can choose to
     view jobs from the current project, across your entire organization, or
     only jobs that you initiated.
   - **Chart view**:
     - **Finished jobs**: displays timeline data for completed queries,
       distinguishing between jobs that completed successfully and jobs that
       errored.
     - **Concurrency**: displays timeline data for query concurrency,
       distinguishing between active jobs and queued jobs.
   - **Group by**: groups displayed jobs by a specific resource, such as owner,
     project, or reservation. For more information, see
     [Group jobs by resource](#group-jobs).
   - **Status**: filters jobs by their current execution state—for
     example, completed, error, active, and queued. Summary counts appear
     directly next to each faceted status filter option to indicate the number
     of jobs in that state.
   - **Project ID**: filters jobs that ran in a specific project.
   - **Reservation ID**: filters jobs that used slots from a specific
     reservation. This helps you monitor how different workloads are consuming
     reserved capacity.
   - **Owner**: filters jobs by the email address of the user or service account
     that started the job.
   - **Job ID**: filters for a specific job by its unique alphanumeric
     identifier.
   - **Query hash**: filters for jobs with a specific query hash. A query hash
     identifies the logic of a query, ignoring differences in comments,
     parameter values, UDFs, and literals, which helps you find all executions
     of the same query logic. This field appears for successful
     [GoogleSQL](/bigquery/docs/reference/standard-sql/query-syntax)
     queries that are not cache hits.
   - **Labels**: filters jobs based on custom metadata labels that you or your
     organization have attached to them. This lets you categorize and track
     jobs by department or application.
   - **Query insights**: filters jobs that BigQuery has
     identified as having specific performance issues, such as slot contention,
     memory shuffle capacity exceeded, and data input scale change.
   - **Slot time more than**: filters for jobs that consumed more than a
     specified amount of slot-milliseconds. This is a key metric for identifying
     resource-intensive queries.
   - **Duration more than**: filters for jobs that took longer than a specified
     amount of time to complete. Use this to find queries that are running
     slower than expected.
   - **Bytes processed more than**: filters for jobs that scanned more than a
     specified amount of data. This helps you identify queries that might be
     contributing to high data processing costs.
   - **Job category**: filters jobs by the type of operation performed, such as
     standard SQL queries or continuous queries used for real-time data
     processing.
   - **Job creation reason**: filters jobs based on why BigQuery
     created them, such as when a query exceeds a timeout or produces results
     too large for a single response.
   - **Job priority**: filters jobs by their execution priority, such as
     interactive or batch jobs.

### View job timeline metrics

The jobs explorer includes an interactive metric chart that displays timeline
data for the queries that match your filter criteria. You can use this
chart to evaluate workload patterns and identify sudden increases in completed,
active, or queued jobs. For organization-wide historical concurrency trends
across longer time windows, see
[Metric timeline charts](/bigquery/docs/admin-resource-charts#metric-timeline-charts).

To configure the metrics chart in the jobs explorer, do the following:

1. Go to the **Jobs explorer** page.

   [Go to Jobs explorer](https://console.cloud.google.com/bigquery/admin/jobs-explorer)
2. Go to the **Filters** pane. If this pane isn't visible, click
   insert\_chart **Show filters**.
3. Select the metric you want to display in the chart:

   - **Finished jobs**: displays timeline data for completed queries,
     distinguishing between jobs that completed successfully and jobs that
     errored.
   - **Concurrency**: displays timeline data for query concurrency,
     distinguishing between active jobs and queued jobs.

### Group jobs by resource

To aggregate job statistics and compare consumption across your organization,
you can group jobs by owner, project, or reservation instead of viewing
individual jobs in an unaggregated table.

To group jobs, do the following:

1. Go to the **Jobs explorer** page.

   [Go to Jobs explorer](https://console.cloud.google.com/bigquery/admin/jobs-explorer)
2. Go to the **Filters** pane. If this pane isn't visible, click
   insert\_chart **Show filters**.
3. Click **Group by** and select one of the following options:

   - **None** (default): displays the unaggregated table of individual jobs.
   - **Owner**: groups jobs by the email address of the user or service account
     that ran the job.
   - **Project**: groups jobs by project ID.
   - **Reservation**: groups jobs by reservation ID.

When you set **Group by** to **Owner**, **Project**, or **Reservation**,
BigQuery displays an aggregated view with summary panels for each
resource. Each panel displays the following summary statistics:

- **Active jobs**: the number of running jobs.
- **Queued jobs**: the number of jobs waiting in the query queue.
- **Errored jobs**: the number of jobs that failed to complete.
- **Completed jobs**: the number of jobs that completed successfully.
- **Slot time**: the total slot-milliseconds consumed by jobs for that
  resource.
- **Bytes processed**: the total volume of data scanned by jobs for that
  resource.

To inspect the individual jobs associated with a specific resource, click the
panel for that resource to expand it and display a filtered table of its jobs.

## Troubleshoot job performance

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** To request feedback or support for this feature, send an email to
[bq-performance-troubleshooting+feedback@google.com](mailto:bq-performance-troubleshooting+feedback@google.com).

To diagnose and troubleshoot queries, you can view execution metrics, SQL text,
and historical performance variances on the **Job details** page.

### View job details

To view a job's details and analyze its query execution, do the following:

1. Go to the **Jobs explorer** page.

   [Go to Jobs explorer](https://console.cloud.google.com/bigquery/admin/jobs-explorer)
2. Optional: To narrow the displayed jobs, [filter](#filter-jobs) the jobs.
3. Click the job ID of the job you want to investigate. For queries that don't
   create a job, the query ID appears and the link is disabled. Clicking a valid
   job ID opens the **Job details** page with the **Performance** tab displayed
   by default.

### Available query information

To help you diagnose query performance, the **Performance** tab in the job
details compiles the following information and metrics, when applicable:

- **Job details**: information about the job, including the job ID, creation
  time, bytes processed, and slot usage. For more information, see [View job
  details](/bigquery/docs/managing-jobs#view-job).
- **Execution history**: a list of historical executions of the query, grouped
  by query hash. You can select a job from this list to compare directly against
  your current job. For more information, see [Compare jobs](#compare-jobs).
- **Execution graph**: a visual representation of the query execution stages.
  Expand the **Execution graph** section to inspect slot contention, shuffle
  capacity, and data input scale. For more information, see
  [Get query performance insights](/bigquery/docs/query-insights).

  The following example shows an execution graph with SQL text mapping enabled:
- **System load during execution**: a summary of the compute resources and
  reservation settings allocated during job execution.

## Diagnose performance regressions by comparing jobs and systems

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** To request feedback or support for this feature, send an email to
[bq-performance-troubleshooting+feedback@google.com](mailto:bq-performance-troubleshooting+feedback@google.com).

The performance comparison tool lets you analyze performance differences between
two query jobs or across two system intervals. The analysis shows query
details, resource utilization shifts, and system environment settings that
differ significantly between your baseline and target environments.

### Understand comparison analysis

The comparison tool evaluates performance across query-level metrics and
system-level factors. You can turn on the **Show only significant differences**
toggle to limit the view to metrics with a variance larger than 20%.

Significant differences are color-coded to help you scan for issues:

- **Green**: the metric improved (for example, a shorter query duration in the
  target run).
- **Yellow**: the metric degraded by less than 20%.
- **Red**: the metric degraded by more than 20%.

### Compare two jobs

To compare a baseline job against a target job execution, do the following:

1. Open the **Jobs explorer** page.

   [Go to Jobs explorer](https://console.cloud.google.com/bigquery/admin/jobs-explorer)
2. Optional: To narrow the displayed jobs, [filter](#filter-jobs) the jobs.
3. Click the job ID of your baseline job to open the **Job details** page, and
   select the **Performance** tab.
4. In the **Actions** menu, click **Compare Job**.
5. In the **Job one (baseline job)** field, click **Browse** to open the
   **Similar comparable jobs** pane.
6. Select the target job you want to compare against your baseline, and click
   **Compare**.
7. Optional: To focus on major performance regressions, turn on **Show only
   significant differences**. This limits the view to metrics with a variance
   larger than 20%.

To change the jobs being compared at any time, click **Browse** in the baseline
or target job fields and select a new job from the comparable jobs list.

#### Query-level analysis

After comparing two jobs, you can view the **Query level analysis** section,
which compares two job executions across three tabs:

- **Metrics**: compares core query metrics, such as job duration, slot time,
  bytes processed, and unused accelerators.
- **SQL text**: displays the SQL statements for both jobs and highlights text
  differences.
- **Execution graph**: compares the [execution
  graphs](/bigquery/docs/query-plan-explanation) of both jobs stage-by-stage to
  pinpoint where bottlenecks occurred.

### Compare two system intervals

Administrators and analysts can analyze broader environment metrics by
executing a system performance comparison. This tool lets you compare
historical intervals across specific reservations and projects to understand
utilization shifts and isolate whether performance degradation originated
internally or externally to your workload.

You can navigate to the system performance comparison view in any of the following ways:

- On the **Job details** page, after you
  [compare two jobs](#compare-two-jobs), click **View more** in the
  **System level outputs** section to view system comparison details.
- If you use Gemini Cloud Assist to perform a system comparison,
  then Gemini Cloud Assist generates a link that opens
  the system comparison results.

To perform a system-level comparison over separate time periods, do the
following:

1. From the **System performance comparison** view, click **System**.
2. Select the system where you want to analyze performance by clicking
   **Browse** and selecting a reservation or project scope.
3. Define the comparison timeframes:
   - **Target Interval**: select the date and time window for the period
     experiencing performance issues, and click **Apply**.
   - **Baseline Interval**: select the reference date and time window to act as
     your performance benchmark, and click **Apply**.

#### System-level analysis

After comparing intervals, the view maps utilization shifts, concurrency
variations, and setting differences across the selected environment against its
parent group. This helps you determine if slot contention or configuration
regressions are impacting your workload. The data is generated under three
blocks:

- **Project**: compares job concurrency, queued concurrency, and total slot
  usage at the project level.
- **Reservation**: compares reservation utilization, idle slot sharing, and
  project concurrency across shared
  [reservations](/bigquery/docs/reservations-intro).
- **Config analysis**: compares workload management settings between the two
  runs, such as max reservation size caps and idle slot borrowing rules.

## Use agentic performance troubleshooting insights

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

To provide feedback or request support for this feature, send an email to
[bq-performance-troubleshooting+feedback@google.com](mailto:bq-performance-troubleshooting+feedback@google.com).

When you monitor administration tasks or evaluate performance comparisons,
BigQuery integrates underlying observability diagnostics with
Gemini Cloud Assist to turn the chat pane into an active
troubleshooting assistant as you troubleshoot job-level and system-level
anomalies.

The insights are access controlled; without sufficient permissions,
the insights you receive might be limited. For more information about
permissions, see [Control access to resources with IAM](/bigquery/docs/control-access-to-resources-iam).

### Troubleshoot performance in chat

To initialize context-aware troubleshooting and act on performance insights, do
the following:

1. To open the Gemini Cloud Assist chat pane and automatically
   load your relevant job or system context, do one of the following:
   - In the **Jobs explorer** or **Job history** pages, hover over a job and
     click astrophotography\_mode
     **Gemini** in that table row.
   - In the **Workload management** page, hover over a reservation and click
     astrophotography\_mode **Gemini** in
     that table row.
   - In the **Studio**, **Monitoring** or **Jobs explorer**, click
     astrophotography\_mode **Gemini**.
2. Submit a prompt in natural language. For example, ask Gemini to
   explain why a job is running slow, analyze specific job statistics, analyze
   specific reservation performance, troubleshoot system performance issues, or
   compare performance variances between two similar historical jobs.
3. If an organization-level or reservation-level threshold is breached, such as
   severe slot queuing due to an unexpected surge in active project concurrency,
   review the generated **Performance Insights** report. This report details
   critical bottlenecks such as the following:
   - **Increased Queued Concurrency**: spikes in concurrent query demands that
     exceed soft concurrency limits or reservation slot allotments.
   - **Increased Project Concurrency**: tracking the exact high-concurrency
     projects or top user accounts driving the system load across shared
     reservations or on-demand quotas.
4. Observe the **Key Metrics Comparison** table to trace precise numeric
   differences, such as shifts in average project concurrency, queue slots, or
   maximum reservation slot caps.
5. Execute inline solutions directly through actionable handoff links generated
   by Gemini Cloud Assist. These shortcuts redirect you to
   specific in-product tools with pre-populated context to answer your questions
   and resolve issues:

   - **Edit reservation**: opens the workload management side panel to adjust
     maximum reservation sizes or activate advanced scale capabilities.
   - **View job performance in Job explorer**: opens the performance details
     tab for the particular job.
   - **Compare job performance in Job explorer**: compare the performance of
     two jobs side by side.

## Pricing

Jobs explorer is available at no additional cost. Queries that are used to
populate these charts aren't billed and don't use slots in user-owned
reservations. Queries that process too much data are timed out.

## What's next

- Learn about [reservations](/bigquery/docs/reservations-intro).
- Learn about [purchasing slots](/bigquery/docs/reservations-commitments).
- Learn how to [estimate slot capacity requirements](/bigquery/docs/slot-estimator).
- Learn how to [view slot recommendations and insights](/bigquery/docs/slot-recommender).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
