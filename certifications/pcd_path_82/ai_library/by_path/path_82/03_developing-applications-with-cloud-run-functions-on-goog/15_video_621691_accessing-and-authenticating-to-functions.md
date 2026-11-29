# Accessing and authenticating to functions

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `video_621691` (kind: `video`, order: 15)
- Chunks: 6 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/505/video/621691, https://www.youtube.com/watch?v=4yELoBdZnsQ

## [page] Securing Cloud Run functions - Accessing and authenticating to functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621691
ID: `c2202501576be4e9` | Provenance: `extracted_page`

# Securing Cloud Run functions - Accessing and authenticating to functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621691

Previous

Mark as completed
Next

## [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 0.4-125.8s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=0s
ID: `5d168b50e092707b` | Provenance: `whisper_hq`

Welcome to this module on Securing Cloud Run Functions. In this module, we discuss how to secure Cloud Run Functions with identity and network-based access controls. You learn how to authenticate and authorize access to Cloud Functions, and how to protect Cloud Run Functions and related data with encryption keys. We'll first discuss how you can secure access to your Cloud Run Functions and how to authenticate and authorize to Cloud Run functions during invocation. We'll also discuss how you can protect Cloud Run functions and the associated data. Finally, we'll review what was discussed in this module. Let's get started with securing access to Cloud Run functions. You secure access to Cloud Run functions with identity-based access controls and network-based access controls. To secure access with identity-based access controls, the first step is to validate the identity credential and make sure that the requester is who it says it is. Once the requester's identity has been authenticated, its level of access or permissions can be evaluated. This step is called authorization. By default, functions are deployed as private and require authentication. You can also deploy a function as public and not require authentication. Cloud Run Functions supports two different kinds of identities. Service accounts, which serve as the identity of a non-person like a function, application, or a VM. And user accounts, which represent people, either as individual Google account holders or as part of a Google group. To authenticate to Cloud Run Functions, clients create a token based on the service account or user account credential. The token has a limited lifetime, is passed with the request, and serves to safely authenticate the account. The token-based authentication is used to limit

## [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 125.8-258.22s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=125s
ID: `3ea281f00b80397a` | Provenance: `whisper_hq`

the potential damage that might occur if the service or user account credential is leaked. Cloud Run Functions uses two types of tokens. OAuth 2.0 access tokens used to authenticate API calls, and ID tokens used to authenticate calls to develop a created code, for example, a function calling another function. The tokens are created using the OAuth 2.0 framework and Open Identity Connect, or OIDC. Once the identity of the requesting entity has been confirmed, the permissions of the identity are evaluated. The permissions are granted when the authenticated account was set up. Cloud Run Functions uses Identity and Access Management to evaluate permissions using roles. A role is a set of individual permissions that are grouped together and assigned to the account, either directly or through a policy configuration. Each individual permission in the role set usually corresponds to a single REST API call exposed by the requested service. For more information on this process, see the documentation on authorizing access with IAM. To authorize identities to perform administrative actions like creating, updating, and deleting functions, you add principles or identities a user or service account email to the function with the appropriate IAM roles. Roles include permissions that define a set of allowed actions that can be performed on the function. The predefined roles that are supported by Cloud Run Functions are Cloud Functions Admin, Cloud Functions Developer, Cloud Functions Invoker, and Cloud Functions Viewer. You can authorize access to a function in the Google Cloud Console or with the GCloud CLI. For a complete list of user roles and service accounts used with Cloud Run Functions, see the access control with IAM documentation. For a list of permissions in each role,

## [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 258.86-383.32s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=258s
ID: `98cae7de06b7c4a8` | Provenance: `whisper_hq`

see the Cloud Functions IAM roles documentation. Event-driven functions can only be invoked by the event source that they are subscribed to. HTTP functions can be invoked by different types of identities, for example, a developer who is testing the function, or a service that uses the function. These identities must provide an ID token with the appropriate permissions for authentication and authorization. When testing a function as a developer, you must have a user account to access Cloud Run functions with a role that contains the appropriate permissions on the function being invoked. Then generate an ID token using this account and pass the token in the authorization header of the request to the function. Functions often need access to other resources in Google Cloud to do their work. Every function is associated with a service account that serves as its identity when the function accesses other resources. The service account that a function uses as its identity is known as its runtime service account. Cloud Run functions use a default runtime service account for function identity. The Compute Engine default service account or the App Engine default service account for first generation. Use the default service account for testing and development purposes only. For production, specify a different individual runtime service account when deploying a function and grant the runtime service account only the minimum set of permissions required to achieve its goal. When building services that connect multiple functions, ensure that each function can only send requests to a specific subset of your functions. To configure a receiving function to accept requests from a specific calling function, grant the Cloud Run Invoker role to the calling function's service account

## [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 383.32-513.26s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=383s
ID: `13ae6fd8e09b8c0a` | Provenance: `whisper_hq`

on the receiving function. For Cloud Run functions first generation, grant the Cloud Run function's Invoker role role slash cloud functions dot invoker the calling function must also provide a google signed id token for authentication with the audience field aud set to the url of the receiving function the id token must be sent in an authorization header in the request to the function to learn more about generating the token view the documentation you can also limit access by specifying network settings for Cloud Run functions. Network settings enable you to control network ingress and egress to and from individual functions. Ingress settings restrict whether a function can be invoked by resources outside of your Google Cloud project or VPC service control service perimeter. You can choose to allow all traffic, allow internal traffic only, or allow internal traffic and traffic from cloud load balancing. Internal traffic is traffic from workflows and VPC networks in the same project or VPC service controls perimeter. egress settings control the routing of outbound HTTP requests from a function. To specify egress settings, you must connect functions to a VPC network using a serverless VPC access connector. egress settings control which types of traffic are routed through the connector to your vpc network you can set egress settings to route all outbound traffic from the function through the connector or route only requests to private ips through the connector you can use vpc service controls with cloud run functions to add additional security to your functions to do this you create a service parameter and add one or more projects to the parameter. For shared VPCs, add the host and service projects to the parameter. And restrict the Cloud Functions API by setting up

## [video_transcript] Video 4yELoBdZnsQ
Source: https://www.youtube.com/watch?v=4yELoBdZnsQ
Time: 513.26-544.42s | https://www.youtube.com/watch?v=4yELoBdZnsQ&t=513s
ID: `8c623ef8bb82caf6` | Provenance: `whisper_hq`

organization policies that control the network settings for functions in the service parameter. With the organization policies in place, HTTP functions will only accept traffic that originates from a vpc network within the service perimeter all functions must use a serverless vpc access connector and functions must route all egress traffic through your vpc network View the VPC Service Controls with Cloud Run Functions documentation for more details.

