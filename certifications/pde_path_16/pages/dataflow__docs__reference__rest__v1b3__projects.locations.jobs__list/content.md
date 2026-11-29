# Method: projects. locations. jobs. list Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.jobs/list

- On this page
- [IAM Permissions](#iam-permissions)
- [HTTP request](#http-request)
- [Path parameters](#path-parameters)
- [Query parameters](#query-parameters)
- [Request body](#request-body)
- [Response body](#response-body)
- [Authorization scopes](#authorization-scopes)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Cloud Dataflow](https://docs.cloud.google.com/dataflow/docs)
- [Reference](https://docs.cloud.google.com/dataflow/docs/apis)

Was this helpful?


# Method: projects.locations.jobs.list Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [IAM Permissions](#iam-permissions)
- [HTTP request](#http-request)
- [Path parameters](#path-parameters)
- [Query parameters](#query-parameters)
- [Request body](#request-body)
- [Response body](#response-body)
- [Authorization scopes](#authorization-scopes)
- [Try it](#try-it)

- [HTTP request](#body.HTTP_TEMPLATE)
- [Path parameters](#body.PATH_PARAMETERS)
- [Query parameters](#body.QUERY_PARAMETERS)
- [Request body](#body.request_body)
- [Response body](#body.response_body)
- [Authorization scopes](#body.aspect)
- [Try it!](#try-it)

List the jobs of a project.

To list the jobs of a project in a region, we recommend using `projects.locations.jobs.list` with a [regional endpoint](https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). To list the all jobs across all regions, use `projects.jobs.aggregated`. Using `projects.jobs.list` is not recommended, because you can only get the list of jobs that are running in `us-central1`.

`projects.locations.jobs.list` and `projects.jobs.list` support filtering the list of jobs by name. Filtering by name isn't supported by `projects.jobs.aggregated`.

### IAM Permissions

Requires the `dataflow.jobs.list` permission on the project.

### HTTP request

Choose an endpoint:

global 

Select an option

- [global](?rep_location=global)

`GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs`

The URLs use [gRPC Transcoding](https://google.aip.dev/127) syntax.

### Path parameters

| Parameters | |
| --- | --- |
| `projectId` | `string`  The project which owns the jobs. |
| `location` | `string`  The [regional endpoint](https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |

### Query parameters

| Parameters | |
| --- | --- |
| `filter` | `enum (Filter)`  The kind of filter to use. |
| `view (deprecated)` | `enum (JobView)`  Deprecated. jobs.list always returns summaries now. Use jobs.get for other JobViews. |
| `pageSize` | `integer`  If there are many jobs, limit response to at most this many. The actual number of jobs returned will be the lesser of max\_responses and an unspecified server-defined limit. |
| `pageToken` | `string`  Set this to the 'nextPageToken' field of a previous response to request additional results in a long list. |
| `name` | `string`  Optional. The job name. |

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `ListJobsResponse`.

### Authorization scopes

Requires one of the following OAuth scopes:

- `https://www.googleapis.com/auth/compute`
- `https://www.googleapis.com/auth/cloud-platform`

For more information, see the [Authentication Overview](/docs/authentication#authorization-gcp).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-29 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-29 UTC."],[],[]]
