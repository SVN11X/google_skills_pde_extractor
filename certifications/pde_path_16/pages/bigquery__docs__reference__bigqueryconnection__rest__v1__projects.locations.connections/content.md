# REST Resource: projects. locations. connections Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/reference/bigqueryconnection/rest/v1/projects.locations.connections

- On this page
- [Resource: Connection](#resource:-connection)
- [CloudSqlProperties](#cloudsqlproperties)
- [DatabaseType](#databasetype)
- [CloudSqlCredential](#cloudsqlcredential)
- [AwsProperties](#awsproperties)
- [AwsAccessRole](#awsaccessrole)
- [AzureProperties](#azureproperties)
- [CloudSpannerProperties](#cloudspannerproperties)
- [CloudResourceProperties](#cloudresourceproperties)
- [SparkProperties](#sparkproperties)
- [MetastoreServiceConfig](#metastoreserviceconfig)
- [SparkHistoryServerConfig](#sparkhistoryserverconfig)
- [SalesforceDataCloudProperties](#salesforcedatacloudproperties)
- [ConnectorConfiguration](#connectorconfiguration)
- [Endpoint](#endpoint)
- [Authentication](#authentication)
- [UsernamePassword](#usernamepassword)
- [Secret](#secret)
- [SecretType](#secrettype)
- [ParameterValue](#parametervalue)
- [Network](#network)
- [PrivateServiceConnect](#privateserviceconnect)
- [Asset](#asset)
- [Methods](#methods)
  - [create](#create)
  - [delete](#delete)
  - [get](#get)
  - [getIamPolicy](#getiampolicy)
  - [list](#list)
  - [patch](#patch)
  - [setIamPolicy](#setiampolicy)
  - [testIamPermissions](#testiampermissions)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Reference](https://docs.cloud.google.com/bigquery/quotas)

Was this helpful?


# REST Resource: projects.locations.connections Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [Resource: Connection](#resource:-connection)
- [CloudSqlProperties](#cloudsqlproperties)
- [DatabaseType](#databasetype)
- [CloudSqlCredential](#cloudsqlcredential)
- [AwsProperties](#awsproperties)
- [AwsAccessRole](#awsaccessrole)
- [AzureProperties](#azureproperties)
- [CloudSpannerProperties](#cloudspannerproperties)
- [CloudResourceProperties](#cloudresourceproperties)
- [SparkProperties](#sparkproperties)
- [MetastoreServiceConfig](#metastoreserviceconfig)
- [SparkHistoryServerConfig](#sparkhistoryserverconfig)
- [SalesforceDataCloudProperties](#salesforcedatacloudproperties)
- [ConnectorConfiguration](#connectorconfiguration)
- [Endpoint](#endpoint)
- [Authentication](#authentication)
- [UsernamePassword](#usernamepassword)
- [Secret](#secret)
- [SecretType](#secrettype)
- [ParameterValue](#parametervalue)
- [Network](#network)
- [PrivateServiceConnect](#privateserviceconnect)
- [Asset](#asset)
- [Methods](#methods)
  - [create](#create)
  - [delete](#delete)
  - [get](#get)
  - [getIamPolicy](#getiampolicy)
  - [list](#list)
  - [patch](#patch)
  - [setIamPolicy](#setiampolicy)
  - [testIamPermissions](#testiampermissions)

- [Resource: Connection](#Connection)
  - [JSON representation](#Connection.SCHEMA_REPRESENTATION)
- [CloudSqlProperties](#CloudSqlProperties)
  - [JSON representation](#CloudSqlProperties.SCHEMA_REPRESENTATION)
- [DatabaseType](#DatabaseType)
- [CloudSqlCredential](#CloudSqlCredential)
  - [JSON representation](#CloudSqlCredential.SCHEMA_REPRESENTATION)
- [AwsProperties](#AwsProperties)
  - [JSON representation](#AwsProperties.SCHEMA_REPRESENTATION)
- [AwsAccessRole](#AwsAccessRole)
  - [JSON representation](#AwsAccessRole.SCHEMA_REPRESENTATION)
- [AzureProperties](#AzureProperties)
  - [JSON representation](#AzureProperties.SCHEMA_REPRESENTATION)
- [CloudSpannerProperties](#CloudSpannerProperties)
  - [JSON representation](#CloudSpannerProperties.SCHEMA_REPRESENTATION)
- [CloudResourceProperties](#CloudResourceProperties)
  - [JSON representation](#CloudResourceProperties.SCHEMA_REPRESENTATION)
- [SparkProperties](#SparkProperties)
  - [JSON representation](#SparkProperties.SCHEMA_REPRESENTATION)
- [MetastoreServiceConfig](#MetastoreServiceConfig)
  - [JSON representation](#MetastoreServiceConfig.SCHEMA_REPRESENTATION)
- [SparkHistoryServerConfig](#SparkHistoryServerConfig)
  - [JSON representation](#SparkHistoryServerConfig.SCHEMA_REPRESENTATION)
- [SalesforceDataCloudProperties](#SalesforceDataCloudProperties)
  - [JSON representation](#SalesforceDataCloudProperties.SCHEMA_REPRESENTATION)
- [ConnectorConfiguration](#ConnectorConfiguration)
  - [JSON representation](#ConnectorConfiguration.SCHEMA_REPRESENTATION)
- [Endpoint](#Endpoint)
  - [JSON representation](#Endpoint.SCHEMA_REPRESENTATION)
- [Authentication](#Authentication)
  - [JSON representation](#Authentication.SCHEMA_REPRESENTATION)
- [UsernamePassword](#UsernamePassword)
  - [JSON representation](#UsernamePassword.SCHEMA_REPRESENTATION)
- [Secret](#Secret)
  - [JSON representation](#Secret.SCHEMA_REPRESENTATION)
- [SecretType](#SecretType)
- [ParameterValue](#ParameterValue)
  - [JSON representation](#ParameterValue.SCHEMA_REPRESENTATION)
- [Network](#Network)
  - [JSON representation](#Network.SCHEMA_REPRESENTATION)
- [PrivateServiceConnect](#PrivateServiceConnect)
  - [JSON representation](#PrivateServiceConnect.SCHEMA_REPRESENTATION)
- [Asset](#Asset)
  - [JSON representation](#Asset.SCHEMA_REPRESENTATION)
- [Methods](#METHODS_SUMMARY)

## Resource: Connection

Configuration parameters to establish connection with an external data source, except the credential attributes.

| JSON representation |
| --- |
| ``` {   "name": string,   "friendlyName": string,   "description": string,   "configuration": {     object (ConnectorConfiguration)   },   "creationTime": string,   "lastModifiedTime": string,   "hasCredential": boolean,   "kmsKeyName": string,    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "cloudSql": {     object (CloudSqlProperties)   },   "aws": {     object (AwsProperties)   },   "azure": {     object (AzureProperties)   },   "cloudSpanner": {     object (CloudSpannerProperties)   },   "cloudResource": {     object (CloudResourceProperties)   },   "spark": {     object (SparkProperties)   },   "salesforceDataCloud": {     object (SalesforceDataCloudProperties)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| `name` | `string`  Output only. The resource name of the connection in the form of: `projects/{projectId}/locations/{locationId}/connections/{connectionId}` |
| `friendlyName` | `string`  User provided display name for the connection. |
| `description` | `string`  User provided description. |
| `configuration` | `object (ConnectorConfiguration)`  Optional. Connector configuration. |
| `creationTime` | `string (int64 format)`  Output only. The creation timestamp of the connection. |
| `lastModifiedTime` | `string (int64 format)`  Output only. The last update timestamp of the connection. |
| `hasCredential` | `boolean`  Output only. True, if credential is configured for this connection. |
| `kmsKeyName` | `string`  Optional. The Cloud KMS key that is used for credentials encryption.  If omitted, internal Google owned encryption keys are used.  Example: `projects/[kms_project_id]/locations/[region]/keyRings/[key_region]/cryptoKeys/[key]` |
| Properties specific to the underlying data source. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `cloudSql` | `object (CloudSqlProperties)`  Cloud SQL properties. |
| `aws` | `object (AwsProperties)`  Amazon Web Services (AWS) properties. |
| `azure` | `object (AzureProperties)`  Azure properties. |
| `cloudSpanner` | `object (CloudSpannerProperties)`  Cloud Spanner properties. |
| `cloudResource` | `object (CloudResourceProperties)`  Cloud Resource properties. |
| `spark` | `object (SparkProperties)`  Spark properties. |
| `salesforceDataCloud` | `object (SalesforceDataCloudProperties)`  Optional. Salesforce DataCloud properties. This field is intended for use only by Salesforce partner projects. This field contains properties for your Salesforce DataCloud connection. |
| End of mutually exclusive fields. | |

## CloudSqlProperties

Connection properties specific to the Cloud SQL.

| JSON representation |
| --- |
| ``` {   "instanceId": string,   "database": string,   "type": enum (DatabaseType),   "credential": {     object (CloudSqlCredential)   },   "serviceAccountId": string } ``` |

| Fields | |
| --- | --- |
| `instanceId` | `string`  Cloud SQL instance ID in the form `project:location:instance`. |
| `database` | `string`  Database name. |
| `type` | `enum (DatabaseType)`  Type of the Cloud SQL database. |
| `credential` | `object (CloudSqlCredential)`  Input only. Cloud SQL credential. |
| `serviceAccountId` | `string`  Output only. The account ID of the service used for the purpose of this connection.  When the connection is used in the context of an operation in BigQuery, this service account will serve as the identity being used for connecting to the CloudSQL instance specified in this connection. |

## DatabaseType

Supported Cloud SQL database types.

| Enums | |
| --- | --- |
| `DATABASE_TYPE_UNSPECIFIED` | Unspecified database type. |
| `POSTGRES` | Cloud SQL for PostgreSQL. |
| `MYSQL` | Cloud SQL for MySQL. |

## CloudSqlCredential

Credential info for the Cloud SQL.

| JSON representation |
| --- |
| ``` {   "username": string,   "password": string } ``` |

| Fields | |
| --- | --- |
| `username` | `string`  The username for the credential. |
| `password` | `string`  The password for the credential. |

## AwsProperties

Connection properties specific to Amazon Web Services (AWS).

| JSON representation |
| --- |
| ``` {    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "accessRole": {     object (AwsAccessRole)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| Authentication method chosen at connection creation. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `accessRole` | `object (AwsAccessRole)`  Authentication using Google owned service account to assume into customer's AWS IAM Role. |
| End of mutually exclusive fields. | |

## AwsAccessRole

Authentication method for Amazon Web Services (AWS) that uses Google owned Google service account to assume into customer's AWS IAM Role.

| JSON representation |
| --- |
| ``` {   "iamRoleId": string,   "identity": string } ``` |

| Fields | |
| --- | --- |
| `iamRoleId` | `string`  The user’s AWS IAM Role that trusts the Google-owned AWS IAM user Connection. |
| `identity` | `string`  A unique Google-owned and Google-generated identity for the Connection. This identity will be used to access the user's AWS IAM Role. |

## AzureProperties

Container for connection properties specific to Azure.

| JSON representation |
| --- |
| ``` {   "application": string,   "clientId": string,   "objectId": string,   "customerTenantId": string,   "redirectUri": string,   "federatedApplicationClientId": string,   "identity": string } ``` |

| Fields | |
| --- | --- |
| `application` | `string`  Output only. The name of the Azure Active Directory Application. |
| `clientId` | `string`  Output only. The client id of the Azure Active Directory Application. |
| `objectId` | `string`  Output only. The object id of the Azure Active Directory Application. |
| `customerTenantId` | `string`  The id of customer's directory that host the data. |
| `redirectUri` | `string`  The URL user will be redirected to after granting consent during connection setup. |
| `federatedApplicationClientId` | `string`  The client ID of the user's Azure Active Directory Application used for a federated connection. |
| `identity` | `string`  Output only. A unique Google-owned and Google-generated identity for the Connection. This identity will be used to access the user's Azure Active Directory Application. |

## CloudSpannerProperties

Connection properties specific to Cloud Spanner.

| JSON representation |
| --- |
| ``` {   "database": string,   "useParallelism": boolean,   "maxParallelism": integer,   "useDataBoost": boolean,   "databaseRole": string } ``` |

| Fields | |
| --- | --- |
| `database` | `string`  Cloud Spanner database in the form `project/instance/database' |
| `useParallelism` | `boolean`  If parallelism should be used when reading from Cloud Spanner |
| `maxParallelism` | `integer`  Allows setting max parallelism per query when executing on Spanner independent compute resources. If unspecified, default values of parallelism are chosen that are dependent on the Cloud Spanner instance configuration.  REQUIRES: `useParallelism` must be set.  REQUIRES: `useDataBoost` must be set. |
| `useDataBoost` | `boolean`  If set, the request will be executed via Spanner independent compute resources.  REQUIRES: `useParallelism` must be set. |
| `databaseRole` | `string`  Optional. Cloud Spanner database role for fine-grained access control. The Cloud Spanner admin should have provisioned the database role with appropriate permissions, such as `SELECT` and `INSERT`. Other users should only use roles provided by their Cloud Spanner admins.  For more details, see [About fine-grained access control](https://cloud.google.com/spanner/docs/fgac-about).  REQUIRES: The database role name must start with a letter, and can only contain letters, numbers, and underscores. |

## CloudResourceProperties

Container for connection properties for delegation of access to GCP resources.

| JSON representation |
| --- |
| ``` {   "serviceAccountId": string } ``` |

| Fields | |
| --- | --- |
| `serviceAccountId` | `string`  Output only. The account ID of the service created for the purpose of this connection.  The service account does not have any permissions associated with it when it is created. After creation, customers delegate permissions to the service account. When the connection is used in the context of an operation in BigQuery, the service account will be used to connect to the desired resources in GCP.  The account ID is in the form of: @gcp-sa-bigquery-cloudresource.iam.gserviceaccount.com |

## SparkProperties

Container for connection properties to execute stored procedures for Apache Spark.

| JSON representation |
| --- |
| ``` {   "serviceAccountId": string,   "metastoreServiceConfig": {     object (MetastoreServiceConfig)   },   "sparkHistoryServerConfig": {     object (SparkHistoryServerConfig)   } } ``` |

| Fields | |
| --- | --- |
| `serviceAccountId` | `string`  Output only. The account ID of the service created for the purpose of this connection.  The service account does not have any permissions associated with it when it is created. After creation, customers delegate permissions to the service account. When the connection is used in the context of a stored procedure for Apache Spark in BigQuery, the service account is used to connect to the desired resources in Google Cloud.  The account ID is in the form of: bqcx--@gcp-sa-bigquery-consp.iam.gserviceaccount.com |
| `metastoreServiceConfig` | `object (MetastoreServiceConfig)`  Optional. Dataproc Metastore Service configuration for the connection. |
| `sparkHistoryServerConfig` | `object (SparkHistoryServerConfig)`  Optional. Spark History Server configuration for the connection. |

## MetastoreServiceConfig

Configuration of the Dataproc Metastore Service.

| JSON representation |
| --- |
| ``` {   "metastoreService": string } ``` |

| Fields | |
| --- | --- |
| `metastoreService` | `string`  Optional. Resource name of an existing Dataproc Metastore service.  Example:   - `projects/[projectId]/locations/[region]/services/[serviceId]` |

## SparkHistoryServerConfig

Configuration of the Spark History Server.

| JSON representation |
| --- |
| ``` {   "dataprocCluster": string } ``` |

| Fields | |
| --- | --- |
| `dataprocCluster` | `string`  Optional. Resource name of an existing Dataproc Cluster to act as a Spark History Server for the connection.  Example:   - `projects/[projectId]/regions/[region]/clusters/[cluster_name]` |

## SalesforceDataCloudProperties

Connection properties specific to Salesforce DataCloud. This is intended for use only by Salesforce partner projects.

| JSON representation |
| --- |
| ``` {   "instanceUri": string,   "identity": string,   "tenantId": string } ``` |

| Fields | |
| --- | --- |
| `instanceUri` | `string`  The URL to the user's Salesforce DataCloud instance. |
| `identity` | `string`  Output only. A unique Google-owned and Google-generated service account identity for the connection. |
| `tenantId` | `string`  The ID of the user's Salesforce tenant. |

## ConnectorConfiguration

Represents concrete parameter values for Connector Configuration.

| JSON representation |
| --- |
| ``` {   "connectorId": string,   "endpoint": {     object (Endpoint)   },   "authentication": {     object (Authentication)   },   "network": {     object (Network)   },   "asset": {     object (Asset)   },   "parameters": {     string: {       object (ParameterValue)     },     ...   } } ``` |

| Fields | |
| --- | --- |
| `connectorId` | `string`  Required. Immutable. The ID of the Connector these parameters are configured for. |
| `endpoint` | `object (Endpoint)`  Specifies how to reach the remote system this connection is pointing to. |
| `authentication` | `object (Authentication)`  Client authentication. |
| `network` | `object (Network)`  Networking configuration. |
| `asset` | `object (Asset)`  Data asset. |
| `parameters` | `map (key: string, value: object (ParameterValue))`  Optional. A map of name-value pairs for connector-specific parameters. These extra configuration parameters aren't standardized in the configuration sections.  To update a single parameter value, call `ConnectionService.UpdateConnection` with `updateMask` set to `configuration.parameters.parameter_id`. If `parameterId` doesn't fit the `[a-zA-Z0-9_]+` pattern, `parameterId` should be escaped with backticks—for example, `` configuration.parameters.`parameter id` ``. |

## Endpoint

Remote endpoint specification.

| JSON representation |
| --- |
| ``` {    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "hostPort": string   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `hostPort` | `string`  Host and port in a format of `hostname:port` as defined in <https://www.ietf.org/rfc/rfc3986.html#section-3.2.2> and <https://www.ietf.org/rfc/rfc3986.html#section-3.2.3>. |
| End of mutually exclusive fields. | |

## Authentication

Client authentication.

| JSON representation |
| --- |
| ``` {   "usernamePassword": {     object (UsernamePassword)   },   "serviceAccount": string,   "parameters": {     string: {       object (ParameterValue)     },     ...   } } ``` |

| Fields | |
| --- | --- |
| `usernamePassword` | `object (UsernamePassword)`  Username/password authentication. |
| `serviceAccount` | `string`  Output only. Google-managed service account associated with this connection, e.g., `service-{project_number}@gcp-sa-bigqueryconnection.iam.gserviceaccount.com`. BigQuery jobs using this connection will act as `serviceAccount` identity while connecting to the datasource. |
| `parameters` | `map (key: string, value: object (ParameterValue))`  Optional. A map of name-value pairs for connector-specific parameters. These extra configuration parameters aren't standardized in the configuration sections.  To update a single parameter value, call `ConnectionService.UpdateConnection` with `updateMask` set to `configuration.parameters.parameter_id`. If `parameterId` doesn't fit the `[a-zA-Z0-9_]+` pattern, `parameterId` should be escaped with backticks—for example, `` configuration.parameters.`parameter id` ``. |

## UsernamePassword

Username and Password authentication.

| JSON representation |
| --- |
| ``` {   "username": string,   "password": {     object (Secret)   } } ``` |

| Fields | |
| --- | --- |
| `username` | `string`  Required. Username. |
| `password` | `object (Secret)`  Required. Password. |

## Secret

Secret value parameter.

| JSON representation |
| --- |
| ``` {   "secretType": enum (SecretType),    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "plaintext": string   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| `secretType` | `enum (SecretType)`  Output only. Indicates type of secret. Can be used to check type of stored secret value even if it's `INPUT_ONLY`. |
| Required. Secret value. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `plaintext` | `string`  Input only. Secret as plaintext. |
| End of mutually exclusive fields. | |

## SecretType

Indicates type of stored secret.

| Enums | |
| --- | --- |
| `SECRET_TYPE_UNSPECIFIED` |  |
| `PLAINTEXT` |  |

## ParameterValue

Represents a value for a connector parameter.

| JSON representation |
| --- |
| ``` {    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "stringValue": string,   "boolValue": boolean,   "int32Value": integer,   "doubleValue": number,   "secretValue": {     object (Secret)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `stringValue` | `string`  A string parameter value. |
| `boolValue` | `boolean`  A boolean parameter value. |
| `int32Value` | `integer`  An int32 parameter value. |
| `doubleValue` | `number`  A double parameter value. |
| `secretValue` | `object (Secret)`  A secret parameter value. Allowed only for Authentication parameters. |
| End of mutually exclusive fields. | |

## Network

Network related configuration.

| JSON representation |
| --- |
| ``` {    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "privateServiceConnect": {     object (PrivateServiceConnect)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `privateServiceConnect` | `object (PrivateServiceConnect)`  Private Service Connect networking configuration. |
| End of mutually exclusive fields. | |

## PrivateServiceConnect

Private Service Connect configuration.

| JSON representation |
| --- |
| ``` {   "networkAttachment": string } ``` |

| Fields | |
| --- | --- |
| `networkAttachment` | `string`  Required. Network Attachment name in the format of `projects/{project}/regions/{region}/networkAttachments/{networkattachment}`. |

## Asset

Data Asset - a resource within instance of the system, reachable under specified endpoint. For example a database name in a SQL DB.

| JSON representation |
| --- |
| ``` {   "database": string,   "googleCloudResource": string } ``` |

| Fields | |
| --- | --- |
| `database` | `string`  Name of the database. |
| `googleCloudResource` | `string`  Full Google Cloud resource name - <https://cloud.google.com/apis/design/resource_names#full_resource_name>. Example: `//library.googleapis.com/shelves/shelf1/books/book2` |

| Methods | |
| --- | --- |
| `create` | Creates a new connection. |
| `delete` | Deletes connection and associated credential. |
| `get` | Returns specified connection. |
| `getIamPolicy` | Gets the access control policy for a resource. |
| `list` | Returns a list of connections in the given project. |
| `patch` | Updates the specified connection. |
| `setIamPolicy` | Sets the access control policy on the specified resource. |
| `testIamPermissions` | Returns permissions that a caller has on the specified resource. |

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-08-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-08-27 UTC."],[],[]]
