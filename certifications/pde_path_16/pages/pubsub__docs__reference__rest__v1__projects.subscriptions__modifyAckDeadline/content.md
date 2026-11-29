# Method: projects. subscriptions. modify Ack Deadline Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/pubsub/docs/reference/rest/v1/projects.subscriptions/modifyAckDeadline

- On this page
- [HTTP request](#http-request)
- [Path parameters](#path-parameters)
- [Request body](#request-body)
- [Response body](#response-body)
- [Authorization scopes](#authorization-scopes)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [Pub/Sub](https://docs.cloud.google.com/pubsub/docs)
- [Reference](https://docs.cloud.google.com/pubsub/docs/apis)


# Method: projects.subscriptions.modifyAckDeadline Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [HTTP request](#http-request)
- [Path parameters](#path-parameters)
- [Request body](#request-body)
- [Response body](#response-body)
- [Authorization scopes](#authorization-scopes)
- [Try it](#try-it)

- [HTTP request](#body.HTTP_TEMPLATE)
- [Path parameters](#body.PATH_PARAMETERS)
- [Request body](#body.request_body)
  - [JSON representation](#body.request_body.SCHEMA_REPRESENTATION)
- [Response body](#body.response_body)
- [Authorization scopes](#body.aspect)
- [Try it!](#try-it)

Modifies the ack deadline for a specific message. This method is useful to indicate that more time is needed to process a message by the subscriber, or to make the message available for redelivery if the processing was interrupted. Note that this does not modify the subscription-level `ackDeadlineSeconds` used for subsequent messages.

### HTTP request

Choose a location:

`POST https://pubsub.googleapis.com/v1/{subscription}:modifyAckDeadline`

### Path parameters

| Parameters | |
| --- | --- |
| `subscription` | `string`  Required. The name of the subscription. Format is `projects/{project}/subscriptions/{sub}`. |

### Request body

The request body contains data with the following structure:

| JSON representation |
| --- |
| ``` {   "ackIds": [     string   ],   "ackDeadlineSeconds": integer } ``` |

| Fields | |
| --- | --- |
| `ackIds[]` | `string`  Required. List of acknowledgment IDs. |
| `ackDeadlineSeconds` | `integer`  Required. The new ack deadline with respect to the time this request was sent to the Pub/Sub system. For example, if the value is 10, the new ack deadline will expire 10 seconds after the `subscriptions.modifyAckDeadline` call was made. Specifying zero might immediately make the message available for delivery to another subscriber client. This typically results in an increase in the rate of message redeliveries (that is, duplicates). The minimum deadline you can specify is 0 seconds. The maximum deadline you can specify in a single request is 600 seconds (10 minutes). |

### Response body

If successful, the response body is an empty JSON object.

### Authorization scopes

Requires one of the following OAuth scopes:

- `https://www.googleapis.com/auth/pubsub`
- `https://www.googleapis.com/auth/cloud-platform`

For more information, see the [Authentication Overview](/docs/authentication#authorization-gcp).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-05-14 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-05-14 UTC."],[],[]]
