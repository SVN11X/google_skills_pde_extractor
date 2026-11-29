# REST Resource: tables Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/reference/rest/v2/tables

- On this page
- [Resource: Table](#resource:-table)
- [TableSchema](#tableschema)
- [TableFieldSchema](#tablefieldschema)
- [DataPolicyOption](#datapolicyoption)
- [DataPolicyList](#datapolicylist)
- [FieldElementType](#fieldelementtype)
- [GeneratedColumn](#generatedcolumn)
- [GeneratedMode](#generatedmode)
- [GeneratedExpressionInfo](#generatedexpressioninfo)
- [TimePartitioning](#timepartitioning)
- [RangePartitioning](#rangepartitioning)
- [Clustering](#clustering)
- [PartitioningDefinition](#partitioningdefinition)
- [PartitionedColumn](#partitionedcolumn)
- [ViewDefinition](#viewdefinition)
- [UserDefinedFunctionResource](#userdefinedfunctionresource)
- [PrivacyPolicy](#privacypolicy)
- [AggregationThresholdPolicy](#aggregationthresholdpolicy)
- [MaterializedViewDefinition](#materializedviewdefinition)
- [MaterializedViewStatus](#materializedviewstatus)
- [ExternalDataConfiguration](#externaldataconfiguration)
- [FileSetSpecType](#filesetspectype)
- [CsvOptions](#csvoptions)
- [JsonOptions](#jsonoptions)
- [BigtableOptions](#bigtableoptions)
- [BigtableColumnFamily](#bigtablecolumnfamily)
- [BigtableColumn](#bigtablecolumn)
- [BigtableProtoConfig](#bigtableprotoconfig)
- [GoogleSheetsOptions](#googlesheetsoptions)
- [HivePartitioningOptions](#hivepartitioningoptions)
- [DecimalTargetType](#decimaltargettype)
- [AvroOptions](#avrooptions)
- [JsonExtension](#jsonextension)
- [ParquetOptions](#parquetoptions)
- [MapTargetType](#maptargettype)
- [ObjectMetadata](#objectmetadata)
- [MetadataCacheMode](#metadatacachemode)
- [BigLakeConfiguration](#biglakeconfiguration)
- [FileFormat](#fileformat)
- [TableFormat](#tableformat)
- [Streamingbuffer](#streamingbuffer)
- [SnapshotDefinition](#snapshotdefinition)
- [CloneDefinition](#clonedefinition)
- [TableConstraints](#tableconstraints)
- [PrimaryKey](#primarykey)
- [ForeignKey](#foreignkey)
- [ColumnReference](#columnreference)
- [ExternalCatalogTableOptions](#externalcatalogtableoptions)
- [StorageDescriptor](#storagedescriptor)
- [SerDeInfo](#serdeinfo)
- [Methods](#methods)
  - [delete](#delete)
  - [get](#get)
  - [getIamPolicy](#getiampolicy)
  - [insert](#insert)
  - [list](#list)
  - [patch](#patch)
  - [setIamPolicy](#setiampolicy)
  - [testIamPermissions](#testiampermissions)
  - [update](#update)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Reference](https://docs.cloud.google.com/bigquery/quotas)

Was this helpful?


# REST Resource: tables Stay organized with collections Save and categorize content based on your preferences.

- On this page
- [Resource: Table](#resource:-table)
- [TableSchema](#tableschema)
- [TableFieldSchema](#tablefieldschema)
- [DataPolicyOption](#datapolicyoption)
- [DataPolicyList](#datapolicylist)
- [FieldElementType](#fieldelementtype)
- [GeneratedColumn](#generatedcolumn)
- [GeneratedMode](#generatedmode)
- [GeneratedExpressionInfo](#generatedexpressioninfo)
- [TimePartitioning](#timepartitioning)
- [RangePartitioning](#rangepartitioning)
- [Clustering](#clustering)
- [PartitioningDefinition](#partitioningdefinition)
- [PartitionedColumn](#partitionedcolumn)
- [ViewDefinition](#viewdefinition)
- [UserDefinedFunctionResource](#userdefinedfunctionresource)
- [PrivacyPolicy](#privacypolicy)
- [AggregationThresholdPolicy](#aggregationthresholdpolicy)
- [MaterializedViewDefinition](#materializedviewdefinition)
- [MaterializedViewStatus](#materializedviewstatus)
- [ExternalDataConfiguration](#externaldataconfiguration)
- [FileSetSpecType](#filesetspectype)
- [CsvOptions](#csvoptions)
- [JsonOptions](#jsonoptions)
- [BigtableOptions](#bigtableoptions)
- [BigtableColumnFamily](#bigtablecolumnfamily)
- [BigtableColumn](#bigtablecolumn)
- [BigtableProtoConfig](#bigtableprotoconfig)
- [GoogleSheetsOptions](#googlesheetsoptions)
- [HivePartitioningOptions](#hivepartitioningoptions)
- [DecimalTargetType](#decimaltargettype)
- [AvroOptions](#avrooptions)
- [JsonExtension](#jsonextension)
- [ParquetOptions](#parquetoptions)
- [MapTargetType](#maptargettype)
- [ObjectMetadata](#objectmetadata)
- [MetadataCacheMode](#metadatacachemode)
- [BigLakeConfiguration](#biglakeconfiguration)
- [FileFormat](#fileformat)
- [TableFormat](#tableformat)
- [Streamingbuffer](#streamingbuffer)
- [SnapshotDefinition](#snapshotdefinition)
- [CloneDefinition](#clonedefinition)
- [TableConstraints](#tableconstraints)
- [PrimaryKey](#primarykey)
- [ForeignKey](#foreignkey)
- [ColumnReference](#columnreference)
- [ExternalCatalogTableOptions](#externalcatalogtableoptions)
- [StorageDescriptor](#storagedescriptor)
- [SerDeInfo](#serdeinfo)
- [Methods](#methods)
  - [delete](#delete)
  - [get](#get)
  - [getIamPolicy](#getiampolicy)
  - [insert](#insert)
  - [list](#list)
  - [patch](#patch)
  - [setIamPolicy](#setiampolicy)
  - [testIamPermissions](#testiampermissions)
  - [update](#update)

- [Resource: Table](#Table)
  - [JSON representation](#Table.SCHEMA_REPRESENTATION)
- [TableSchema](#TableSchema)
  - [JSON representation](#TableSchema.SCHEMA_REPRESENTATION)
- [TableFieldSchema](#TableFieldSchema)
  - [JSON representation](#TableFieldSchema.SCHEMA_REPRESENTATION)
- [DataPolicyOption](#DataPolicyOption)
  - [JSON representation](#DataPolicyOption.SCHEMA_REPRESENTATION)
- [DataPolicyList](#DataPolicyList)
  - [JSON representation](#DataPolicyList.SCHEMA_REPRESENTATION)
- [FieldElementType](#FieldElementType)
  - [JSON representation](#FieldElementType.SCHEMA_REPRESENTATION)
- [GeneratedColumn](#GeneratedColumn)
  - [JSON representation](#GeneratedColumn.SCHEMA_REPRESENTATION)
- [GeneratedMode](#GeneratedMode)
- [GeneratedExpressionInfo](#GeneratedExpressionInfo)
  - [JSON representation](#GeneratedExpressionInfo.SCHEMA_REPRESENTATION)
- [TimePartitioning](#TimePartitioning)
  - [JSON representation](#TimePartitioning.SCHEMA_REPRESENTATION)
- [RangePartitioning](#RangePartitioning)
  - [JSON representation](#RangePartitioning.SCHEMA_REPRESENTATION)
- [Clustering](#Clustering)
  - [JSON representation](#Clustering.SCHEMA_REPRESENTATION)
- [PartitioningDefinition](#PartitioningDefinition)
  - [JSON representation](#PartitioningDefinition.SCHEMA_REPRESENTATION)
- [PartitionedColumn](#PartitionedColumn)
  - [JSON representation](#PartitionedColumn.SCHEMA_REPRESENTATION)
- [ViewDefinition](#ViewDefinition)
  - [JSON representation](#ViewDefinition.SCHEMA_REPRESENTATION)
- [UserDefinedFunctionResource](#UserDefinedFunctionResource)
  - [JSON representation](#UserDefinedFunctionResource.SCHEMA_REPRESENTATION)
- [PrivacyPolicy](#PrivacyPolicy)
  - [JSON representation](#PrivacyPolicy.SCHEMA_REPRESENTATION)
- [AggregationThresholdPolicy](#AggregationThresholdPolicy)
  - [JSON representation](#AggregationThresholdPolicy.SCHEMA_REPRESENTATION)
- [MaterializedViewDefinition](#MaterializedViewDefinition)
  - [JSON representation](#MaterializedViewDefinition.SCHEMA_REPRESENTATION)
- [MaterializedViewStatus](#MaterializedViewStatus)
  - [JSON representation](#MaterializedViewStatus.SCHEMA_REPRESENTATION)
- [ExternalDataConfiguration](#ExternalDataConfiguration)
  - [JSON representation](#ExternalDataConfiguration.SCHEMA_REPRESENTATION)
- [FileSetSpecType](#FileSetSpecType)
- [CsvOptions](#CsvOptions)
  - [JSON representation](#CsvOptions.SCHEMA_REPRESENTATION)
- [JsonOptions](#JsonOptions)
  - [JSON representation](#JsonOptions.SCHEMA_REPRESENTATION)
- [BigtableOptions](#BigtableOptions)
  - [JSON representation](#BigtableOptions.SCHEMA_REPRESENTATION)
- [BigtableColumnFamily](#BigtableColumnFamily)
  - [JSON representation](#BigtableColumnFamily.SCHEMA_REPRESENTATION)
- [BigtableColumn](#BigtableColumn)
  - [JSON representation](#BigtableColumn.SCHEMA_REPRESENTATION)
- [BigtableProtoConfig](#BigtableProtoConfig)
  - [JSON representation](#BigtableProtoConfig.SCHEMA_REPRESENTATION)
- [GoogleSheetsOptions](#GoogleSheetsOptions)
  - [JSON representation](#GoogleSheetsOptions.SCHEMA_REPRESENTATION)
- [HivePartitioningOptions](#HivePartitioningOptions)
  - [JSON representation](#HivePartitioningOptions.SCHEMA_REPRESENTATION)
- [DecimalTargetType](#DecimalTargetType)
- [AvroOptions](#AvroOptions)
  - [JSON representation](#AvroOptions.SCHEMA_REPRESENTATION)
- [JsonExtension](#JsonExtension)
- [ParquetOptions](#ParquetOptions)
  - [JSON representation](#ParquetOptions.SCHEMA_REPRESENTATION)
- [MapTargetType](#MapTargetType)
- [ObjectMetadata](#ObjectMetadata)
- [MetadataCacheMode](#MetadataCacheMode)
- [BigLakeConfiguration](#BigLakeConfiguration)
  - [JSON representation](#BigLakeConfiguration.SCHEMA_REPRESENTATION)
- [FileFormat](#FileFormat)
- [TableFormat](#TableFormat)
- [Streamingbuffer](#Streamingbuffer)
  - [JSON representation](#Streamingbuffer.SCHEMA_REPRESENTATION)
- [SnapshotDefinition](#SnapshotDefinition)
  - [JSON representation](#SnapshotDefinition.SCHEMA_REPRESENTATION)
- [CloneDefinition](#CloneDefinition)
  - [JSON representation](#CloneDefinition.SCHEMA_REPRESENTATION)
- [TableConstraints](#TableConstraints)
  - [JSON representation](#TableConstraints.SCHEMA_REPRESENTATION)
- [PrimaryKey](#PrimaryKey)
  - [JSON representation](#PrimaryKey.SCHEMA_REPRESENTATION)
- [ForeignKey](#ForeignKey)
  - [JSON representation](#ForeignKey.SCHEMA_REPRESENTATION)
- [ColumnReference](#ColumnReference)
  - [JSON representation](#ColumnReference.SCHEMA_REPRESENTATION)
- [ExternalCatalogTableOptions](#ExternalCatalogTableOptions)
  - [JSON representation](#ExternalCatalogTableOptions.SCHEMA_REPRESENTATION)
- [StorageDescriptor](#StorageDescriptor)
  - [JSON representation](#StorageDescriptor.SCHEMA_REPRESENTATION)
- [SerDeInfo](#SerDeInfo)
  - [JSON representation](#SerDeInfo.SCHEMA_REPRESENTATION)
- [Methods](#METHODS_SUMMARY)

## Resource: Table

| JSON representation |
| --- |
| ``` {   "kind": string,   "etag": string,   "id": string,   "selfLink": string,   "tableReference": {     object (TableReference)   },   "friendlyName": string,   "description": string,   "labels": {     string: string,     ...   },   "schema": {     object (TableSchema)   },   "timePartitioning": {     object (TimePartitioning)   },   "rangePartitioning": {     object (RangePartitioning)   },   "clustering": {     object (Clustering)   },   "requirePartitionFilter": boolean,   "numBytes": string,   "numLongTermBytes": string,   "numRows": string,   "creationTime": string,   "expirationTime": string,   "lastModifiedTime": string,   "type": string,   "view": {     object (ViewDefinition)   },   "materializedView": {     object (MaterializedViewDefinition)   },   "materializedViewStatus": {     object (MaterializedViewStatus)   },   "externalDataConfiguration": {     object (ExternalDataConfiguration)   },   "biglakeConfiguration": {     object (BigLakeConfiguration)   },   "location": string,   "streamingBuffer": {     object (Streamingbuffer)   },   "encryptionConfiguration": {     object (EncryptionConfiguration)   },   "snapshotDefinition": {     object (SnapshotDefinition)   },   "defaultCollation": string,   "defaultRoundingMode": enum (RoundingMode),   "cloneDefinition": {     object (CloneDefinition)   },   "numTimeTravelPhysicalBytes": string,   "numTotalLogicalBytes": string,   "numActiveLogicalBytes": string,   "numLongTermLogicalBytes": string,   "numTotalPhysicalBytes": string,   "numActivePhysicalBytes": string,   "numLongTermPhysicalBytes": string,   "numPartitions": string,   "maxStaleness": string,   "tableConstraints": {     object (TableConstraints)   },   "resourceTags": {     string: string,     ...   },   "replicas": [     {       object (TableReference)     }   ],   "externalCatalogTableOptions": {     object (ExternalCatalogTableOptions)   },   "partitionDefinition": {     object (PartitioningDefinition)   } } ``` |

| Fields | |
| --- | --- |
| `kind` | `string`  The type of resource ID. |
| `etag` | `string`  Output only. A hash of this resource. |
| `id` | `string`  Output only. An opaque ID uniquely identifying the table. |
| `selfLink` | `string`  Output only. A URL that can be used to access this resource again. |
| `tableReference` | `object (TableReference)`  Required. Reference describing the ID of this table. |
| `friendlyName` | `string`  Optional. A descriptive name for this table. |
| `description` | `string`  Optional. A user-friendly description of this table. |
| `labels` | `map (key: string, value: string)`  The labels associated with this table. You can use these to organize and group your tables. Label keys and values can be no longer than 63 characters, can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter and each label in the list must have a different key. |
| `schema` | `object (TableSchema)`  Optional. Describes the schema of this table. |
| `timePartitioning` | `object (TimePartitioning)`  If specified, configures time-based partitioning for this table. |
| `rangePartitioning` | `object (RangePartitioning)`  If specified, configures range partitioning for this table. |
| `clustering` | `object (Clustering)`  Clustering specification for the table. Must be specified with time-based partitioning, data in the table will be first partitioned and subsequently clustered. |
| `requirePartitionFilter` | `boolean`  Optional. If set to true, queries over this table require a partition filter that can be used for partition elimination to be specified. |
| `numBytes` | `string (Int64Value format)`  Output only. The size of this table in logical bytes, excluding any data in the streaming buffer. |
| `numLongTermBytes` | `string (Int64Value format)`  Output only. The number of logical bytes in the table that are considered "long-term storage". |
| `numRows` | `string (UInt64Value format)`  Output only. The number of rows of data in this table, excluding any data in the streaming buffer. |
| `creationTime` | `string (int64 format)`  Output only. The time when this table was created, in milliseconds since the epoch. |
| `expirationTime` | `string (Int64Value format)`  Optional. The time when this table expires, in milliseconds since the epoch. If not present, the table will persist indefinitely. Expired tables will be deleted and their storage reclaimed. The defaultTableExpirationMs property of the encapsulating dataset can be used to set a default expirationTime on newly created tables. |
| `lastModifiedTime` | `string (uint64 format)`  Output only. The time when this table was last modified, in milliseconds since the epoch. |
| `type` | `string`  Output only. Describes the table type. The following values are supported:   - `TABLE`: A normal BigQuery table. - `VIEW`: A virtual table defined by a SQL query. - `EXTERNAL`: A table that references data stored in an external storage system, such as Google Cloud Storage. - `MATERIALIZED_VIEW`: A precomputed view defined by a SQL query. - `SNAPSHOT`: An immutable BigQuery table that preserves the contents of a base table at a particular time. See additional information on [table snapshots](https://cloud.google.com/bigquery/docs/table-snapshots-intro).   The default value is `TABLE`. |
| `view` | `object (ViewDefinition)`  Optional. The view definition. |
| `materializedView` | `object (MaterializedViewDefinition)`  Optional. The materialized view definition. |
| `materializedViewStatus` | `object (MaterializedViewStatus)`  Output only. The materialized view status. |
| `externalDataConfiguration` | `object (ExternalDataConfiguration)`  Optional. Describes the data format, location, and other properties of a table stored outside of BigQuery. By defining these properties, the data source can then be queried as if it were a standard BigQuery table. |
| `biglakeConfiguration` | `object (BigLakeConfiguration)`  Optional. Specifies the configuration of a BigQuery table for Apache Iceberg. |
| `location` | `string`  Output only. The geographic location where the table resides. This value is inherited from the dataset. |
| `streamingBuffer` | `object (Streamingbuffer)`  Output only. Contains information regarding this table's streaming buffer, if one is present. This field will be absent if the table is not being streamed to or if there is no data in the streaming buffer. |
| `encryptionConfiguration` | `object (EncryptionConfiguration)`  Custom encryption configuration (e.g., Cloud KMS keys). |
| `snapshotDefinition` | `object (SnapshotDefinition)`  Output only. Contains information about the snapshot. This value is set via snapshot creation. |
| `defaultCollation` | `string`  Optional. Defines the default collation specification of new STRING fields in the table. During table creation or update, if a STRING field is added to this table without explicit collation specified, then the table inherits the table default collation. A change to this field affects only fields added afterwards, and does not alter the existing fields. The following values are supported:   - 'und:ci': undetermined locale, case insensitive. - '': empty string. Default to case-sensitive behavior. |
| `defaultRoundingMode` | `enum (RoundingMode)`  Optional. Defines the default rounding mode specification of new decimal fields (NUMERIC OR BIGNUMERIC) in the table. During table creation or update, if a decimal field is added to this table without an explicit rounding mode specified, then the field inherits the table default rounding mode. Changing this field doesn't affect existing fields. |
| `cloneDefinition` | `object (CloneDefinition)`  Output only. Contains information about the clone. This value is set via the clone operation. |
| `numTimeTravelPhysicalBytes` | `string (Int64Value format)`  Output only. Number of physical bytes used by time travel storage (deleted or changed data). This data is not kept in real time, and might be delayed by a few seconds to a few minutes. |
| `numTotalLogicalBytes` | `string (Int64Value format)`  Output only. Total number of logical bytes in the table or materialized view. |
| `numActiveLogicalBytes` | `string (Int64Value format)`  Output only. Number of logical bytes that are less than 90 days old. |
| `numLongTermLogicalBytes` | `string (Int64Value format)`  Output only. Number of logical bytes that are more than 90 days old. |
| `numTotalPhysicalBytes` | `string (Int64Value format)`  Output only. The physical size of this table in bytes. This also includes storage used for time travel. This data is not kept in real time, and might be delayed by a few seconds to a few minutes. |
| `numActivePhysicalBytes` | `string (Int64Value format)`  Output only. Number of physical bytes less than 90 days old. This data is not kept in real time, and might be delayed by a few seconds to a few minutes. |
| `numLongTermPhysicalBytes` | `string (Int64Value format)`  Output only. Number of physical bytes more than 90 days old. This data is not kept in real time, and might be delayed by a few seconds to a few minutes. |
| `numPartitions` | `string (Int64Value format)`  Output only. The number of partitions present in the table or materialized view. This data is not kept in real time, and might be delayed by a few seconds to a few minutes. |
| `maxStaleness` | `string`  Optional. The maximum staleness of data that could be returned when the table (or stale MV) is queried. Staleness encoded as a string encoding of sql IntervalValue type. |
| `tableConstraints` | `object (TableConstraints)`  Optional. Tables Primary Key and Foreign Key information |
| `resourceTags` | `map (key: string, value: string)`  Optional. The [tags](https://cloud.google.com/bigquery/docs/tags) attached to this table. Tag keys are globally unique. Tag key is expected to be in the namespaced format, for example "123456789012/environment" where 123456789012 is the ID of the parent organization or project resource for this tag key. Tag value is expected to be the short name, for example "Production". See [Tag definitions](https://cloud.google.com/iam/docs/tags-access-control#definitions) for more details. |
| `replicas[]` | `object (TableReference)`  Optional. Output only. Table references of all replicas currently active on the table. |
| `externalCatalogTableOptions` | `object (ExternalCatalogTableOptions)`  Optional. Options defining open source compatible table. |
| `partitionDefinition` | `object (PartitioningDefinition)`  Optional. The partition information for all table formats, including managed partitioned tables, hive partitioned tables, iceberg partitioned, and metastore partitioned tables. This field is only populated for metastore partitioned tables. For other table formats, this is an output only field. |

## TableSchema

Schema of a table

| JSON representation |
| --- |
| ``` {   "fields": [     {       object (TableFieldSchema)     }   ] } ``` |

| Fields | |
| --- | --- |
| `fields[]` | `object (TableFieldSchema)`  Describes the fields in a table. |

## TableFieldSchema

A field in TableSchema

| JSON representation |
| --- |
| ``` {   "name": string,   "type": string,   "mode": string,   "fields": [     {       object (TableFieldSchema)     }   ],   "description": string,   "policyTags": {     "names": [       string     ]   },   "dataGovernanceTagsInfo": {     "dataGovernanceTags": {       string: string,       ...     }   },   "dataPolicies": [     {       object (DataPolicyOption)     }   ],   "dataPolicyList": {     object (DataPolicyList)   },   "maxLength": string,   "precision": string,   "scale": string,   "roundingMode": enum (RoundingMode),   "collation": string,   "defaultValueExpression": string,   "rangeElementType": {     object (FieldElementType)   },   "generatedColumn": {     object (GeneratedColumn)   } } ``` |

| Fields | |
| --- | --- |
| `name` | `string`  Required. The field name. The name must contain only letters (a-z, A-Z), numbers (0-9), or underscores (\_), and must start with a letter or underscore. The maximum length is 300 characters. |
| `type` | `string`  Required. The field data type. Possible values include:   - STRING - BYTES - INTEGER (or INT64) - FLOAT (or FLOAT64) - BOOLEAN (or BOOL) - TIMESTAMP - DATE - TIME - DATETIME - GEOGRAPHY - NUMERIC - BIGNUMERIC - JSON - RECORD (or STRUCT) - RANGE   Use of RECORD/STRUCT indicates that the field contains a nested schema. |
| `mode` | `string`  Optional. The field mode. Possible values include NULLABLE, REQUIRED and REPEATED. The default value is NULLABLE. |
| `fields[]` | `object (TableFieldSchema)`  Optional. Describes the nested schema fields if the type property is set to RECORD. |
| `description` | `string`  Optional. The field description. The maximum length is 1,024 characters. |
| `policyTags` | `object`  Optional. The policy tags attached to this field, used for field-level access control. If not set, defaults to empty policyTags. |
| `policyTags.names[]` | `string`  A list of policy tag resource names. For example, "projects/1/locations/eu/taxonomies/2/policyTags/3". At most 1 policy tag is currently allowed. |
| `dataGovernanceTagsInfo` | `object`  Optional. Specifies the data governance tags on this field. This field works with other column-level security fields as follows:   - **Precedence**: If a data governance tag is attached to a column, it takes precedence over the policy tag attached to the column. However, if a data policy is attached to a column, it takes precedence over the data governance tag. - **Patching behavior**: Describes how this field behaves during a `Table.patch` schema update:   - **Unset**: If the `dataGovernanceTagsInfo` field is omitted from the update request, the existing tags on the column are preserved.   - **Empty Field**: To clear data governance tags from a column, send the `dataGovernanceTagsInfo` field as an empty object. This removes all tags from the column.   - **Updating tags**: To replace an existing tag, send the field with the new tag. |
| `dataGovernanceTagsInfo.dataGovernanceTags` | `map (key: string, value: string)`  Optional. The data governance tags added to this field are used for field-level access control. Only one data governance tag is currently supported on a field. Tag keys are globally unique. Tag key is expected to be in the namespaced format, for example "parent-id/pii" where parent-id is the ID of the parent organization or project resource for this tag key. Tag value is expected to be the short name, for example "sensitive". See [Tag definitions](https://cloud.google.com/iam/docs/tags-access-control#definitions) for more details. For example: "parent-id/pii": "sensitive", "myProject/cost\_center": "sales" |
| `dataPolicies[]` | `object (DataPolicyOption)`  Optional. Data policies attached to this field, used for field-level access control. |
| `dataPolicyList` | `object (DataPolicyList)`  Optional. Specifies data policies attached to this field, used for field-level access control. When set, this will be the source of truth for data policy information. |
| `maxLength` | `string (int64 format)`  Optional. Maximum length of values of this field for STRINGS or BYTES.  If maxLength is not specified, no maximum length constraint is imposed on this field.  If type = "STRING", then maxLength represents the maximum UTF-8 length of strings in this field.  If type = "BYTES", then maxLength represents the maximum number of bytes in this field.  It is invalid to set this field if type ≠ "STRING" and ≠ "BYTES". |
| `precision` | `string (int64 format)`  Optional. Precision (maximum number of total digits in base 10) and scale (maximum number of digits in the fractional part in base 10) constraints for values of this field for NUMERIC or BIGNUMERIC.  It is invalid to set precision or scale if type ≠ "NUMERIC" and ≠ "BIGNUMERIC".  If precision and scale are not specified, no value range constraint is imposed on this field insofar as values are permitted by the type.  Values of this NUMERIC or BIGNUMERIC field must be in this range when:   - Precision (P) and scale (S) are specified: [-10P-S + 10-S, 10P-S - 10-S] - Precision (P) is specified but not scale (and thus scale is interpreted to be equal to zero): [-10P + 1, 10P - 1].   Acceptable values for precision and scale if both are specified:   - If type = "NUMERIC": 1 ≤ precision - scale ≤ 29 and 0 ≤ scale ≤ 9. - If type = "BIGNUMERIC": 1 ≤ precision - scale ≤ 38 and 0 ≤ scale ≤ 38.   Acceptable values for precision if only precision is specified but not scale (and thus scale is interpreted to be equal to zero):   - If type = "NUMERIC": 1 ≤ precision ≤ 29. - If type = "BIGNUMERIC": 1 ≤ precision ≤ 38.   If scale is specified but not precision, then it is invalid. |
| `scale` | `string (int64 format)`  Optional. See documentation for precision. |
| `roundingMode` | `enum (RoundingMode)`  Optional. Specifies the rounding mode to be used when storing values of NUMERIC and BIGNUMERIC type. |
| `collation` | `string`  Optional. Field collation can be set only when the type of field is STRING. The following values are supported:   - 'und:ci': undetermined locale, case insensitive. - '': empty string. Default to case-sensitive behavior. |
| `defaultValueExpression` | `string`  Optional. A SQL expression to specify the [default value](https://cloud.google.com/bigquery/docs/default-values) for this field. |
| `rangeElementType` | `object (FieldElementType)`  Optional. The subtype of the RANGE, if the type of this field is RANGE. If the type is RANGE, this field is required. Values for the field element type can be the following:   - DATE - DATETIME - TIMESTAMP |
| `generatedColumn` | `object (GeneratedColumn)`  Optional. Definition of how values are generated for the field. Only valid for top-level schema fields (not nested fields). |

## DataPolicyOption

Data policy option. For more information, see [Mask data by applying data policies to a column](https://docs.cloud.google.com/bigquery/docs/column-data-masking#data-policies-on-column).

| JSON representation |
| --- |
| ``` {   "name": string } ``` |

| Fields | |
| --- | --- |
| `name` | `string`  Data policy resource name in the form of projects/projectId/locations/locationId/dataPolicies/data\_policy\_id. |

## DataPolicyList

A list of data policy options. For more information, see [Mask data by applying data policies to a column](https://docs.cloud.google.com/bigquery/docs/column-data-masking#data-policies-on-column).

| JSON representation |
| --- |
| ``` {   "dataPolicies": [     {       object (DataPolicyOption)     }   ] } ``` |

| Fields | |
| --- | --- |
| `dataPolicies[]` | `object (DataPolicyOption)`  Contains a list of data policy options. At most 9 data policies are allowed per field. |

## FieldElementType

Represents the type of a field element.

| JSON representation |
| --- |
| ``` {   "type": string } ``` |

| Fields | |
| --- | --- |
| `type` | `string`  Required. The type of a field element. For more information, see `TableFieldSchema.type`. |

## GeneratedColumn

Optional. Definition of how values are generated for the field. Only valid for top-level schema fields (not nested fields).

| JSON representation |
| --- |
| ``` {   "generatedMode": enum (GeneratedMode),    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "generatedExpressionInfo": {     object (GeneratedExpressionInfo)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| `generatedMode` | `enum (GeneratedMode)`  Optional. Dictates when system generated values are used to populate the field. |
| Captures the metadata for the generated column. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `generatedExpressionInfo` | `object (GeneratedExpressionInfo)`  Definition of the expression used to generate the field. |
| End of mutually exclusive fields. | |

## GeneratedMode

Dictates when system generated values are used to populate the field.

| Enums | |
| --- | --- |
| `GENERATED_MODE_UNSPECIFIED` | Unspecified GeneratedMode will default to GENERATED\_ALWAYS. |
| `GENERATED_ALWAYS` | Field can only have system generated values. Users cannot manually insert values into the field. |
| `GENERATED_BY_DEFAULT` | Use system generated values only if the user does not explicitly provide a value. |

## GeneratedExpressionInfo

Definition of the expression used to generate the field.

| JSON representation |
| --- |
| ``` {   "generationExpression": string,   "asynchronous": boolean,   "stored": boolean } ``` |

| Fields | |
| --- | --- |
| `generationExpression` | `string`  Optional. The generation expression (e.g. AI.EMBED(...)) used to generate the field. |
| `asynchronous` | `boolean`  Optional. Whether the column generation is done asynchronously. |
| `stored` | `boolean`  Optional. Whether the generated column is stored in the table. |

## TimePartitioning

| JSON representation |
| --- |
| ``` {   "type": string,   "expirationMs": string,   "field": string,   "requirePartitionFilter": boolean } ``` |

| Fields | |
| --- | --- |
| `type` | `string`  Required. The supported types are DAY, HOUR, MONTH, and YEAR, which will generate one partition per day, hour, month, and year, respectively. |
| `expirationMs` | `string (Int64Value format)`  Optional. Number of milliseconds for which to keep the storage for a partition. A wrapper is used here because 0 is an invalid value. |
| `field` | `string`  Optional. If not set, the table is partitioned by pseudo column '\_PARTITIONTIME'; if set, the table is partitioned by this field. The field must be a top-level TIMESTAMP or DATE field. Its mode must be NULLABLE or REQUIRED. A wrapper is used here because an empty string is an invalid value. |
| `requirePartitionFilter (deprecated)` | `boolean`  This item is deprecated!  If set to true, queries over this table require a partition filter that can be used for partition elimination to be specified. This field is deprecated; please set the field with the same name on the table itself instead. This field needs a wrapper because we want to output the default value, false, if the user explicitly set it. |

## RangePartitioning

| JSON representation |
| --- |
| ``` {   "field": string,   "range": {     "start": string,     "end": string,     "interval": string   } } ``` |

| Fields | |
| --- | --- |
| `field` | `string`  Required. The name of the column to partition the table on. It must be a top-level, INT64 column whose mode is NULLABLE or REQUIRED. |
| `range` | `object`  Defines the ranges for range partitioning. |
| `range.start` | `string`  Required. The start of range partitioning, inclusive. This field is an INT64 value represented as a string. |
| `range.end` | `string`  Required. The end of range partitioning, exclusive. This field is an INT64 value represented as a string. |
| `range.interval` | `string`  Required. The width of each interval. This field is an INT64 value represented as a string. |

## Clustering

Configures table clustering.

| JSON representation |
| --- |
| ``` {   "fields": [     string   ] } ``` |

| Fields | |
| --- | --- |
| `fields[]` | `string`  One or more fields on which data should be clustered. Only top-level, non-repeated, simple-type fields are supported. The ordering of the clustering fields should be prioritized from most to least important for filtering purposes.  For additional information, see [Introduction to clustered tables](https://cloud.google.com/bigquery/docs/clustered-tables#limitations). |

## PartitioningDefinition

The partitioning information, which includes managed table, external table and metastore partitioned table partition information.

| JSON representation |
| --- |
| ``` {   "partitionedColumn": [     {       object (PartitionedColumn)     }   ] } ``` |

| Fields | |
| --- | --- |
| `partitionedColumn[]` | `object (PartitionedColumn)`  Optional. Details about each partitioning column. This field is output only for all partitioning types other than metastore partitioned tables. BigQuery native tables only support 1 partitioning column. Other table types may support 0, 1 or more partitioning columns. For metastore partitioned tables, the order must match the definition order in the Hive Metastore, where it must match the physical layout of the table. For example,  CREATE TABLE a\_table(id BIGINT, name STRING) PARTITIONED BY (city STRING, state STRING).  In this case the values must be ['city', 'state'] in that order. |

## PartitionedColumn

The partitioning column information.

| JSON representation |
| --- |
| ``` {   "field": string } ``` |

| Fields | |
| --- | --- |
| `field` | `string`  Required. The name of the partition column. |

## ViewDefinition

Describes the definition of a logical view.

| JSON representation |
| --- |
| ``` {   "query": string,   "userDefinedFunctionResources": [     {       object (UserDefinedFunctionResource)     }   ],   "useLegacySql": boolean,   "privacyPolicy": {     object (PrivacyPolicy)   } } ``` |

| Fields | |
| --- | --- |
| `query` | `string`  Required. A query that BigQuery executes when the view is referenced. |
| `userDefinedFunctionResources[]` | `object (UserDefinedFunctionResource)`  Describes user-defined function resources used in the query. |
| `useLegacySql` | `boolean`  Specifies whether to use BigQuery's legacy SQL for this view. The default value is true. If set to false, the view uses BigQuery's [GoogleSQL](https://docs.cloud.google.com/bigquery/docs/introduction-sql).  Queries and views that reference this view must use the same flag value. A wrapper is used here because the default value is True. |
| `privacyPolicy` | `object (PrivacyPolicy)`  Optional. Specifies the privacy policy for the view. |

## UserDefinedFunctionResource

This is used for defining User Defined Function (UDF) resources only when using legacy SQL. Users of GoogleSQL should leverage either DDL (e.g. CREATE [TEMPORARY] FUNCTION ... ) or the Routines API to define UDF resources.

For additional information on migrating, see: <https://cloud.google.com/bigquery/docs/reference/standard-sql/migrating-from-legacy-sql#differences_in_user-defined_javascript_functions>

| JSON representation |
| --- |
| ``` {   "resourceUri": string,   "inlineCode": string } ``` |

| Fields | |
| --- | --- |
| `resourceUri` | `string`  [Pick one] A code resource to load from a Google Cloud Storage URI (gs://bucket/path). |
| `inlineCode` | `string`  [Pick one] An inline resource that contains code for a user-defined function (UDF). Providing a inline code resource is equivalent to providing a URI for a file containing the same code. |

## PrivacyPolicy

Represents privacy policy that contains the privacy requirements specified by the data owner. Currently, this is only supported on views.

| JSON representation |
| --- |
| ``` {    // The following is a list of mutually exclusive fields. At most one of the   // fields will be set in a response:   "aggregationThresholdPolicy": {     object (AggregationThresholdPolicy)   }   // End of mutually exclusive fields. } ``` |

| Fields | |
| --- | --- |
| Privacy policy associated with this requirement specification. Only one of the privacy methods is allowed per data source object. The following is a list of mutually exclusive fields. At most one of the fields will be set in a response: | |
| `aggregationThresholdPolicy` | `object (AggregationThresholdPolicy)`  Optional. Policy used for aggregation thresholds. |
| End of mutually exclusive fields. | |

## AggregationThresholdPolicy

Represents privacy policy associated with "aggregation threshold" method.

| JSON representation |
| --- |
| ``` {   "privacyUnitColumns": [     string   ],   "threshold": string } ``` |

| Fields | |
| --- | --- |
| `privacyUnitColumns[]` | `string`  Optional. The privacy unit column(s) associated with this policy. For now, only one column per data source object (table, view) is allowed as a privacy unit column. Representing as a repeated field in metadata for extensibility to multiple columns in future. Duplicates and Repeated struct fields are not allowed. For nested fields, use dot notation ("outer.inner") |
| `threshold` | `string (int64 format)`  Optional. The threshold for the "aggregation threshold" policy. |

## MaterializedViewDefinition

Definition and configuration of a materialized view.

| JSON representation |
| --- |
| ``` {   "query": string,   "lastRefreshTime": string,   "enableRefresh": boolean,   "refreshIntervalMs": string,   "allowNonIncrementalDefinition": boolean } ``` |

| Fields | |
| --- | --- |
| `query` | `string`  Required. A query whose results are persisted. |
| `lastRefreshTime` | `string (int64 format)`  Output only. The time when this materialized view was last refreshed, in milliseconds since the epoch. |
| `enableRefresh` | `boolean`  Optional. Enable automatic refresh of the materialized view when the base table is updated. The default value is "true". |
| `refreshIntervalMs` | `string (UInt64Value format)`  Optional. The maximum frequency at which this materialized view will be refreshed. The default value is "1800000" (30 minutes). |
| `allowNonIncrementalDefinition` | `boolean`  Optional. This option declares the intention to construct a materialized view that isn't refreshed incrementally. Non-incremental materialized views support an expanded range of SQL queries. The `allowNonIncrementalDefinition` option can't be changed after the materialized view is created. |

## MaterializedViewStatus

Status of a materialized view. The last refresh timestamp status is omitted here, but is present in the MaterializedViewDefinition message.

| JSON representation |
| --- |
| ``` {   "refreshWatermark": string,   "lastRefreshStatus": {     object (ErrorProto)   } } ``` |

| Fields | |
| --- | --- |
| `refreshWatermark` | `string (Timestamp format)`  Output only. Refresh watermark of materialized view. The base tables' data were collected into the materialized view cache until this time. |
| `lastRefreshStatus` | `object (ErrorProto)`  Output only. Error result of the last automatic refresh. If present, indicates that the last automatic refresh was unsuccessful. |

## ExternalDataConfiguration

| JSON representation |
| --- |
| ``` {   "sourceUris": [     string   ],   "fileSetSpecType": enum (FileSetSpecType),   "schema": {     object (TableSchema)   },   "sourceFormat": string,   "maxBadRecords": integer,   "autodetect": boolean,   "ignoreUnknownValues": boolean,   "compression": string,   "csvOptions": {     object (CsvOptions)   },   "jsonOptions": {     object (JsonOptions)   },   "bigtableOptions": {     object (BigtableOptions)   },   "googleSheetsOptions": {     object (GoogleSheetsOptions)   },   "hivePartitioningOptions": {     object (HivePartitioningOptions)   },   "connectionId": string,   "decimalTargetTypes": [     enum (DecimalTargetType)   ],   "avroOptions": {     object (AvroOptions)   },   "jsonExtension": enum (JsonExtension),   "parquetOptions": {     object (ParquetOptions)   },   "referenceFileSchemaUri": string,   "metadataCacheMode": enum (MetadataCacheMode),   "objectMetadata": enum (ObjectMetadata),   "timeZone": string,   "dateFormat": string,   "datetimeFormat": string,   "timeFormat": string,   "timestampFormat": string } ``` |

| Fields | |
| --- | --- |
| `sourceUris[]` | `string`  [Required] The fully-qualified URIs that point to your data in Google Cloud. For Google Cloud Storage URIs: Each URI can contain one '\*' wildcard character and it must come after the 'bucket' name. Size limits related to load jobs apply to external data sources. For Google Cloud Bigtable URIs: Exactly one URI can be specified and it has be a fully specified and valid HTTPS URL for a Google Cloud Bigtable table. For Google Cloud Datastore backups, exactly one URI can be specified. Also, the '\*' wildcard character is not allowed. |
| `fileSetSpecType` | `enum (FileSetSpecType)`  Optional. Specifies how source URIs are interpreted for constructing the file set to load. By default source URIs are expanded against the underlying storage. Other options include specifying manifest files. Only applicable to object storage systems. |
| `schema` | `object (TableSchema)`  Optional. The schema for the data. Schema is required for CSV and JSON formats if autodetect is not on. Schema is disallowed for Google Cloud Bigtable, Cloud Datastore backups, Avro, ORC and Parquet formats. |
| `sourceFormat` | `string`  [Required] The data format. For CSV files, specify "CSV". For Google sheets, specify "GOOGLE\_SHEETS". For newline-delimited JSON, specify "NEWLINE\_DELIMITED\_JSON". For Avro files, specify "AVRO". For Google Cloud Datastore backups, specify "DATASTORE\_BACKUP". For Apache Iceberg tables, specify "ICEBERG". For ORC files, specify "ORC". For Parquet files, specify "PARQUET". [Beta] For Google Cloud Bigtable, specify "BIGTABLE". |
| `maxBadRecords` | `integer`  Optional. The maximum number of bad records that BigQuery can ignore when reading data. If the number of bad records exceeds this value, an invalid error is returned in the job result. The default value is 0, which requires that all records are valid. This setting is ignored for Google Cloud Bigtable, Google Cloud Datastore backups, Avro, ORC and Parquet formats. |
| `autodetect` | `boolean`  Try to detect schema and format options automatically. Any option specified explicitly will be honored. |
| `ignoreUnknownValues` | `boolean`  Optional. Indicates if BigQuery should allow extra values that are not represented in the table schema. If true, the extra values are ignored. If false, records with extra columns are treated as bad records, and if there are too many bad records, an invalid error is returned in the job result. The default value is false. The sourceFormat property determines what BigQuery treats as an extra value: CSV: Trailing columns JSON: Named values that don't match any column names Google Cloud Bigtable: This setting is ignored. Google Cloud Datastore backups: This setting is ignored. Avro: This setting is ignored. ORC: This setting is ignored. Parquet: This setting is ignored. |
| `compression` | `string`  Optional. The compression type of the data source. Possible values include GZIP and NONE. The default value is NONE. This setting is ignored for Google Cloud Bigtable, Google Cloud Datastore backups, Avro, ORC and Parquet formats. An empty string is an invalid value. |
| `csvOptions` | `object (CsvOptions)`  Optional. Additional properties to set if sourceFormat is set to CSV. |
| `jsonOptions` | `object (JsonOptions)`  Optional. Additional properties to set if sourceFormat is set to JSON. |
| `bigtableOptions` | `object (BigtableOptions)`  Optional. Additional options if sourceFormat is set to BIGTABLE. |
| `googleSheetsOptions` | `object (GoogleSheetsOptions)`  Optional. Additional options if sourceFormat is set to GOOGLE\_SHEETS. |
| `hivePartitioningOptions` | `object (HivePartitioningOptions)`  Optional. When set, configures hive partitioning support. Not all storage formats support hive partitioning -- requesting hive partitioning on an unsupported format will lead to an error, as will providing an invalid specification. |
| `connectionId` | `string`  Optional. The connection specifying the credentials to be used to read external storage, such as Azure Blob, Cloud Storage, or S3. The connectionId can have the form `{projectId}.{locationId};{connectionId}` or `projects/{projectId}/locations/{locationId}/connections/{connectionId}`. |
| `decimalTargetTypes[]` | `enum (DecimalTargetType)`  Defines the list of possible SQL data types to which the source decimal values are converted. This list and the precision and the scale parameters of the decimal field determine the target type. In the order of NUMERIC, BIGNUMERIC, and STRING, a type is picked if it is in the specified list and if it supports the precision and the scale. STRING supports all precision and scale values. If none of the listed types supports the precision and the scale, the type supporting the widest range in the specified list is picked, and if a value exceeds the supported range when reading the data, an error will be thrown.  Example: Suppose the value of this field is ["NUMERIC", "BIGNUMERIC"]. If (precision,scale) is:   - (38,9) -> NUMERIC; - (39,9) -> BIGNUMERIC (NUMERIC cannot hold 30 integer digits); - (38,10) -> BIGNUMERIC (NUMERIC cannot hold 10 fractional digits); - (76,38) -> BIGNUMERIC; - (77,38) -> BIGNUMERIC (error if value exceeds supported range).   This field cannot contain duplicate types. The order of the types in this field is ignored. For example, ["BIGNUMERIC", "NUMERIC"] is the same as ["NUMERIC", "BIGNUMERIC"] and NUMERIC always takes precedence over BIGNUMERIC.  Defaults to ["NUMERIC", "STRING"] for ORC and ["NUMERIC"] for the other file formats. |
| `avroOptions` | `object (AvroOptions)`  Optional. Additional properties to set if sourceFormat is set to AVRO. |
| `jsonExtension` | `enum (JsonExtension)`  Optional. Load option to be used together with sourceFormat newline-delimited JSON to indicate that a variant of JSON is being loaded. To load newline-delimited GeoJSON, specify GEOJSON (and sourceFormat must be set to NEWLINE\_DELIMITED\_JSON). |
| `parquetOptions` | `object (ParquetOptions)`  Optional. Additional properties to set if sourceFormat is set to PARQUET. |
| `referenceFileSchemaUri` | `string`  Optional. When creating an external table, the user can provide a reference file with the table schema. This is enabled for the following formats: AVRO, PARQUET, ORC. |
| `metadataCacheMode` | `enum (MetadataCacheMode)`  Optional. Metadata Cache Mode for the table. Set this to enable caching of metadata from external data source. |
| `objectMetadata` | `enum (ObjectMetadata)`  Optional. ObjectMetadata is used to create Object Tables. Object Tables contain a listing of objects (with their metadata) found at the sourceUris. If ObjectMetadata is set, sourceFormat should be omitted.  Currently SIMPLE is the only supported Object Metadata type. |
| `timeZone` | `string`  Optional. Time zone used when parsing timestamp values that do not have specific time zone information (e.g. 2024-04-20 12:34:56). The expected format is a IANA timezone string (e.g. America/Los\_Angeles). |
| `dateFormat` | `string`  Optional. Format used to parse DATE values. Supports C-style and SQL-style values. |
| `datetimeFormat` | `string`  Optional. Format used to parse DATETIME values. Supports C-style and SQL-style values. |
| `timeFormat` | `string`  Optional. Format used to parse TIME values. Supports C-style and SQL-style values. |
| `timestampFormat` | `string`  Optional. Format used to parse TIMESTAMP values. Supports C-style and SQL-style values. |

## FileSetSpecType

This enum defines how to interpret source URIs for load jobs and external tables.

| Enums | |
| --- | --- |
| `FILE_SET_SPEC_TYPE_FILE_SYSTEM_MATCH` | This option expands source URIs by listing files from the object store. It is the default behavior if FileSetSpecType is not set. |
| `FILE_SET_SPEC_TYPE_NEW_LINE_DELIMITED_MANIFEST` | This option indicates that the provided URIs are newline-delimited manifest files, with one URI per line. Wildcard URIs are not supported. |

## CsvOptions

Information related to a CSV data source.

| JSON representation |
| --- |
| ``` {   "fieldDelimiter": string,   "skipLeadingRows": string,   "quote": string,   "allowQuotedNewlines": boolean,   "allowJaggedRows": boolean,   "encoding": string,   "preserveAsciiControlCharacters": boolean,   "nullMarker": string,   "nullMarkers": [     string   ],   "sourceColumnMatch": string } ``` |

| Fields | |
| --- | --- |
| `fieldDelimiter` | `string`  Optional. The separator character for fields in a CSV file. The separator is interpreted as a single byte. For files encoded in ISO-8859-1, any single character can be used as a separator. For files encoded in UTF-8, characters represented in decimal range 1-127 (U+0001-U+007F) can be used without any modification. UTF-8 characters encoded with multiple bytes (i.e. U+0080 and above) will have only the first byte used for separating fields. The remaining bytes will be treated as a part of the field. BigQuery also supports the escape sequence "\t" (U+0009) to specify a tab separator. The default value is comma (",", U+002C). |
| `skipLeadingRows` | `string (Int64Value format)`  Optional. The number of rows at the top of a CSV file that BigQuery will skip when reading the data. The default value is 0. This property is useful if you have header rows in the file that should be skipped. When autodetect is on, the behavior is the following:   - skipLeadingRows unspecified - Autodetect tries to detect headers in the first row. If they are not detected, the row is read as data. Otherwise data is read starting from the second row. - skipLeadingRows is 0 - Instructs autodetect that there are no headers and data should be read starting from the first row. - skipLeadingRows = N > 0 - Autodetect skips N-1 rows and tries to detect headers in row N. If headers are not detected, row N is just skipped. Otherwise row N is used to extract column names for the detected schema. |
| `quote` | `string`  Optional. The value that is used to quote data sections in a CSV file. BigQuery converts the string to ISO-8859-1 encoding, and then uses the first byte of the encoded string to split the data in its raw, binary state. The default value is a double-quote ("). If your data does not contain quoted sections, set the property value to an empty string. If your data contains quoted newline characters, you must also set the allowQuotedNewlines property to true. To include the specific quote character within a quoted value, precede it with an additional matching quote character. For example, if you want to escape the default character ' " ', use ' "" '. |
| `allowQuotedNewlines` | `boolean`  Optional. Indicates if BigQuery should allow quoted data sections that contain newline characters in a CSV file. The default value is false. |
| `allowJaggedRows` | `boolean`  Optional. Indicates if BigQuery should accept rows that are missing trailing optional columns. If true, BigQuery treats missing trailing columns as null values. If false, records with missing trailing columns are treated as bad records, and if there are too many bad records, an invalid error is returned in the job result. The default value is false. |
| `encoding` | `string`  Optional. The character encoding of the data. The supported values are UTF-8, ISO-8859-1, UTF-16BE, UTF-16LE, UTF-32BE, and UTF-32LE. The default value is UTF-8. BigQuery decodes the data after the raw, binary data has been split using the values of the quote and fieldDelimiter properties. |
| `preserveAsciiControlCharacters` | `boolean`  Optional. Indicates if the embedded ASCII control characters (the first 32 characters in the ASCII-table, from '\x00' to '\x1F') are preserved. |
| `nullMarker` | `string`  Optional. Specifies a string that represents a null value in a CSV file. For example, if you specify "\N", BigQuery interprets "\N" as a null value when querying a CSV file. The default value is the empty string. If you set this property to a custom value, BigQuery throws an error if an empty string is present for all data types except for STRING and BYTE. For STRING and BYTE columns, BigQuery interprets the empty string as an empty value. |
| `nullMarkers[]` | `string`  Optional. A list of strings represented as SQL NULL value in a CSV file.  nullMarker and nullMarkers can't be set at the same time. If nullMarker is set, nullMarkers has to be not set. If nullMarkers is set, nullMarker has to be not set. If both nullMarker and nullMarkers are set at the same time, a user error would be thrown. Any strings listed in nullMarkers, including empty string would be interpreted as SQL NULL. This applies to all column types. |
| `sourceColumnMatch` | `string`  Optional. Controls the strategy used to match loaded columns to the schema. If not set, a sensible default is chosen based on how the schema is provided. If autodetect is used, then columns are matched by name. Otherwise, columns are matched by position. This is done to keep the behavior backward-compatible. Acceptable values are: POSITION - matches by position. This assumes that the columns are ordered the same way as the schema. NAME - matches by name. This reads the header row as column names and reorders columns to match the field names in the schema. |

## JsonOptions

Json Options for load and make external tables.

| JSON representation |
| --- |
| ``` {   "encoding": string } ``` |

| Fields | |
| --- | --- |
| `encoding` | `string`  Optional. The character encoding of the data. The supported values are UTF-8, UTF-16BE, UTF-16LE, UTF-32BE, and UTF-32LE. The default value is UTF-8. |

## BigtableOptions

Options specific to Google Cloud Bigtable data sources.

| JSON representation |
| --- |
| ``` {   "columnFamilies": [     {       object (BigtableColumnFamily)     }   ],   "ignoreUnspecifiedColumnFamilies": boolean,   "readRowkeyAsString": boolean,   "outputColumnFamiliesAsJson": boolean } ``` |

| Fields | |
| --- | --- |
| `columnFamilies[]` | `object (BigtableColumnFamily)`  Optional. tabledata.list of column families to expose in the table schema along with their types. This list restricts the column families that can be referenced in queries and specifies their value types. You can use this list to do type conversions - see the 'type' field for more details. If you leave this list empty, all column families are present in the table schema and their values are read as BYTES. During a query only the column families referenced in that query are read from Bigtable. |
| `ignoreUnspecifiedColumnFamilies` | `boolean`  Optional. If field is true, then the column families that are not specified in columnFamilies list are not exposed in the table schema. Otherwise, they are read with BYTES type values. The default value is false. |
| `readRowkeyAsString` | `boolean`  Optional. If field is true, then the rowkey column families will be read and converted to string. Otherwise they are read with BYTES type values and users need to manually cast them with CAST if necessary. The default value is false. |
| `outputColumnFamiliesAsJson` | `boolean`  Optional. If field is true, then each column family will be read as a single JSON column. Otherwise they are read as a repeated cell structure containing timestamp/value tuples. The default value is false. |

## BigtableColumnFamily

Information related to a Bigtable column family.

| JSON representation |
| --- |
| ``` {   "familyId": string,   "type": string,   "encoding": string,   "columns": [     {       object (BigtableColumn)     }   ],   "onlyReadLatest": boolean,   "protoConfig": {     object (BigtableProtoConfig)   } } ``` |

| Fields | |
| --- | --- |
| `familyId` | `string`  Identifier of the column family. |
| `type` | `string`  Optional. The type to convert the value in cells of this column family. The values are expected to be encoded using HBase Bytes.toBytes function when using the BINARY encoding value. Following BigQuery types are allowed (case-sensitive):   - BYTES - STRING - INTEGER - FLOAT - BOOLEAN - JSON   Default type is BYTES. This can be overridden for a specific column by listing that column in 'columns' and specifying a type for it. |
| `encoding` | `string`  Optional. The encoding of the values when the type is not STRING. Acceptable encoding values are: TEXT - indicates values are alphanumeric text strings. BINARY - indicates values are encoded using HBase Bytes.toBytes family of functions. PROTO\_BINARY - indicates values are encoded using serialized proto messages. This can only be used in combination with JSON type. This can be overridden for a specific column by listing that column in 'columns' and specifying an encoding for it. |
| `columns[]` | `object (BigtableColumn)`  Optional. Lists of columns that should be exposed as individual fields as opposed to a list of (column name, value) pairs. All columns whose qualifier matches a qualifier in this list can be accessed as `<family field name>.<column field name>`. Other columns can be accessed as a list through the `<family field name>.Column` field. |
| `onlyReadLatest` | `boolean`  Optional. If this is set only the latest version of value are exposed for all columns in this column family. This can be overridden for a specific column by listing that column in 'columns' and specifying a different setting for that column. |
| `protoConfig` | `object (BigtableProtoConfig)`  Optional. Protobuf-specific configurations, only takes effect when the encoding is PROTO\_BINARY. |

## BigtableColumn

Information related to a Bigtable column.

| JSON representation |
| --- |
| ``` {   "qualifierEncoded": string,   "qualifierString": string,   "fieldName": string,   "type": string,   "encoding": string,   "onlyReadLatest": boolean,   "protoConfig": {     object (BigtableProtoConfig)   } } ``` |

| Fields | |
| --- | --- |
| `qualifierEncoded` | `string (BytesValue format)`  [Required] Qualifier of the column. Columns in the parent column family that has this exact qualifier are exposed as `<family field name>.<column field name>` field. If the qualifier is valid UTF-8 string, it can be specified in the qualifierString field. Otherwise, a base-64 encoded value must be set to qualifierEncoded. The column field name is the same as the column qualifier. However, if the qualifier is not a valid BigQuery field identifier i.e. does not match [a-zA-Z][a-zA-Z0-9\_]\*, a valid identifier must be provided as fieldName. |
| `qualifierString` | `string`  Qualifier string. |
| `fieldName` | `string`  Optional. If the qualifier is not a valid BigQuery field identifier i.e. does not match [a-zA-Z][a-zA-Z0-9\_]\*, a valid identifier must be provided as the column field name and is used as field name in queries. |
| `type` | `string`  Optional. The type to convert the value in cells of this column. The values are expected to be encoded using HBase Bytes.toBytes function when using the BINARY encoding value. Following BigQuery types are allowed (case-sensitive):   - BYTES - STRING - INTEGER - FLOAT - BOOLEAN - JSON   Default type is BYTES. 'type' can also be set at the column family level. However, the setting at this level takes precedence if 'type' is set at both levels. |
| `encoding` | `string`  Optional. The encoding of the values when the type is not STRING. Acceptable encoding values are: TEXT - indicates values are alphanumeric text strings. BINARY - indicates values are encoded using HBase Bytes.toBytes family of functions. PROTO\_BINARY - indicates values are encoded using serialized proto messages. This can only be used in combination with JSON type. 'encoding' can also be set at the column family level. However, the setting at this level takes precedence if 'encoding' is set at both levels. |
| `onlyReadLatest` | `boolean`  Optional. If this is set, only the latest version of value in this column are exposed. 'onlyReadLatest' can also be set at the column family level. However, the setting at this level takes precedence if 'onlyReadLatest' is set at both levels. |
| `protoConfig` | `object (BigtableProtoConfig)`  Optional. Protobuf-specific configurations, only takes effect when the encoding is PROTO\_BINARY. |

## BigtableProtoConfig

Information related to a Bigtable protobuf column.

| JSON representation |
| --- |
| ``` {   "schemaBundleId": string,   "protoMessageName": string } ``` |

| Fields | |
| --- | --- |
| `schemaBundleId` | `string`  Optional. The ID of the Bigtable SchemaBundle resource associated with this protobuf. The ID should be referred to within the parent table, e.g., `foo` rather than `projects/{project}/instances/{instance}/tables/{table}/schemaBundles/foo`. See [more details on Bigtable SchemaBundles](https://docs.cloud.google.com/bigtable/docs/create-manage-protobuf-schemas). |
| `protoMessageName` | `string`  Optional. The fully qualified proto message name of the protobuf. In the format of "foo.bar.Message". |

## GoogleSheetsOptions

Options specific to Google Sheets data sources.

| JSON representation |
| --- |
| ``` {   "skipLeadingRows": string,   "range": string } ``` |

| Fields | |
| --- | --- |
| `skipLeadingRows` | `string (Int64Value format)`  Optional. The number of rows at the top of a sheet that BigQuery will skip when reading the data. The default value is 0. This property is useful if you have header rows that should be skipped. When autodetect is on, the behavior is the following: \* skipLeadingRows unspecified - Autodetect tries to detect headers in the first row. If they are not detected, the row is read as data. Otherwise data is read starting from the second row. \* skipLeadingRows is 0 - Instructs autodetect that there are no headers and data should be read starting from the first row. \* skipLeadingRows = N > 0 - Autodetect skips N-1 rows and tries to detect headers in row N. If headers are not detected, row N is just skipped. Otherwise row N is used to extract column names for the detected schema. |
| `range` | `string`  Optional. Range of a sheet to query from. Only used when non-empty. Typical format: sheet\_name!top\_left\_cell\_id:bottom\_right\_cell\_id For example: sheet1!A1:B20 |

## HivePartitioningOptions

Options for configuring hive partitioning detect.

| JSON representation |
| --- |
| ``` {   "mode": string,   "sourceUriPrefix": string,   "requirePartitionFilter": boolean,   "fields": [     string   ] } ``` |

| Fields | |
| --- | --- |
| `mode` | `string`  Optional. When set, what mode of hive partitioning to use when reading data. The following modes are supported:   - AUTO: automatically infer partition key name(s) and type(s). - STRINGS: automatically infer partition key name(s). All types are strings. - CUSTOM: partition key schema is encoded in the source URI prefix.   Not all storage formats support hive partitioning. Requesting hive partitioning on an unsupported format will lead to an error. Currently supported formats are: JSON, CSV, ORC, Avro and Parquet. |
| `sourceUriPrefix` | `string`  Optional. When hive partition detection is requested, a common prefix for all source uris must be required. The prefix must end immediately before the partition key encoding begins. For example, consider files following this data layout:  gs://bucket/path\_to\_table/dt=2019-06-01/country=USA/id=7/file.avro  gs://bucket/path\_to\_table/dt=2019-05-31/country=CA/id=3/file.avro  When hive partitioning is requested with either AUTO or STRINGS detection, the common prefix can be either of gs://bucket/path\_to\_table or gs://bucket/path\_to\_table/.  CUSTOM detection requires encoding the partitioning schema immediately after the common prefix. For CUSTOM, any of   - gs://bucket/path\_to\_table/{dt:DATE}/{country:STRING}/{id:INTEGER} - gs://bucket/path\_to\_table/{dt:STRING}/{country:STRING}/{id:INTEGER} - gs://bucket/path\_to\_table/{dt:DATE}/{country:STRING}/{id:STRING}   would all be valid source URI prefixes. |
| `requirePartitionFilter` | `boolean`  Optional. If set to true, queries over this table require a partition filter that can be used for partition elimination to be specified.  Note that this field should only be true when creating a permanent external table or querying a temporary external table.  Hive-partitioned loads with requirePartitionFilter explicitly set to true will fail. |
| `fields[]` | `string`  Output only. For permanent external tables, this field is populated with the hive partition keys in the order they were inferred. The types of the partition keys can be deduced by checking the table schema (which will include the partition keys). Not every API will populate this field in the output. For example, Tables.Get will populate it, but Tables.List will not contain this field. |

## DecimalTargetType

The data types that could be used as a target type when converting decimal values.

| Enums | |
| --- | --- |
| `DECIMAL_TARGET_TYPE_UNSPECIFIED` | Invalid type. |
| `NUMERIC` | Decimal values could be converted to NUMERIC type. |
| `BIGNUMERIC` | Decimal values could be converted to BIGNUMERIC type. |
| `STRING` | Decimal values could be converted to STRING type. |

## AvroOptions

Options for external data sources.

| JSON representation |
| --- |
| ``` {   "useAvroLogicalTypes": boolean } ``` |

| Fields | |
| --- | --- |
| `useAvroLogicalTypes` | `boolean`  Optional. If sourceFormat is set to "AVRO", indicates whether to interpret logical types as the corresponding BigQuery data type (for example, TIMESTAMP), instead of using the raw type (for example, INTEGER). |

## JsonExtension

Used to indicate that a JSON variant, rather than normal JSON, is being used as the sourceFormat. This should only be used in combination with the JSON source format.

| Enums | |
| --- | --- |
| `JSON_EXTENSION_UNSPECIFIED` | The default if provided value is not one included in the enum, or the value is not specified. The source format is parsed without any modification. |
| `GEOJSON` | Use GeoJSON variant of JSON. See <https://tools.ietf.org/html/rfc7946>. |

## ParquetOptions

Parquet Options for load and make external tables.

| JSON representation |
| --- |
| ``` {   "enumAsString": boolean,   "enableListInference": boolean,   "mapTargetType": enum (MapTargetType) } ``` |

| Fields | |
| --- | --- |
| `enumAsString` | `boolean`  Optional. Indicates whether to infer Parquet ENUM logical type as STRING instead of BYTES by default. |
| `enableListInference` | `boolean`  Optional. Indicates whether to use schema inference specifically for Parquet LIST logical type. |
| `mapTargetType` | `enum (MapTargetType)`  Optional. Indicates how to represent a Parquet map if present. |

## MapTargetType

Indicates the map target type. Only applies to parquet maps.

| Enums | |
| --- | --- |
| `MAP_TARGET_TYPE_UNSPECIFIED` | In this mode, the map will have the following schema: struct map\_field\_name { repeated struct key\_value { key value } }. |
| `ARRAY_OF_STRUCT` | In this mode, the map will have the following schema: repeated struct map\_field\_name { key value }. |

## ObjectMetadata

Supported Object Metadata Types.

| Enums | |
| --- | --- |
| `OBJECT_METADATA_UNSPECIFIED` | Unspecified by default. |
| `SIMPLE` | Directory listing of objects. |

## MetadataCacheMode

MetadataCacheMode identifies if the table should use metadata caching for files from external source (eg Google Cloud Storage).

| Enums | |
| --- | --- |
| `METADATA_CACHE_MODE_UNSPECIFIED` | Unspecified metadata cache mode. |
| `AUTOMATIC` | Set this mode to trigger automatic background refresh of metadata cache from the external source. Queries will use the latest available cache version within the table's maxStaleness interval. |
| `MANUAL` | Set this mode to enable triggering manual refresh of the metadata cache from external source. Queries will use the latest manually triggered cache version within the table's maxStaleness interval. |

## BigLakeConfiguration

Configuration for BigQuery tables for Apache Iceberg (formerly BigLake managed tables.)

| JSON representation |
| --- |
| ``` {   "connectionId": string,   "storageUri": string,   "fileFormat": enum (FileFormat),   "tableFormat": enum (TableFormat) } ``` |

| Fields | |
| --- | --- |
| `connectionId` | `string`  Optional. The connection specifying the credentials to be used to read and write to external storage, such as Cloud Storage. The connectionId can have the form `{project}.{location}.{connectionId}` or `projects/{project}/locations/{location}/connections/{connectionId}". |
| `storageUri` | `string`  Optional. The fully qualified location prefix of the external folder where table data is stored. The '\*' wildcard character is not allowed. The URI should be in the format `gs://bucket/path_to_table/` |
| `fileFormat` | `enum (FileFormat)`  Optional. The file format the table data is stored in. |
| `tableFormat` | `enum (TableFormat)`  Optional. The table format the metadata only snapshots are stored in. |

## FileFormat

Supported file formats for BigQuery tables for Apache Iceberg.

| Enums | |
| --- | --- |
| `FILE_FORMAT_UNSPECIFIED` | Default Value. |
| `PARQUET` | Apache Parquet format. |

## TableFormat

Supported table formats for BigQuery tables for Apache Iceberg.

| Enums | |
| --- | --- |
| `TABLE_FORMAT_UNSPECIFIED` | Default Value. |
| `ICEBERG` | Apache Iceberg format. |

## Streamingbuffer

| JSON representation |
| --- |
| ``` {   "estimatedBytes": string,   "estimatedRows": string,   "oldestEntryTime": string } ``` |

| Fields | |
| --- | --- |
| `estimatedBytes` | `string`  Output only. A lower-bound estimate of the number of bytes currently in the streaming buffer. |
| `estimatedRows` | `string`  Output only. A lower-bound estimate of the number of rows currently in the streaming buffer. |
| `oldestEntryTime` | `string (uint64 format)`  Output only. Contains the timestamp of the oldest entry in the streaming buffer, in milliseconds since the epoch, if the streaming buffer is available. |

## SnapshotDefinition

Information about base table and snapshot time of the snapshot.

| JSON representation |
| --- |
| ``` {   "baseTableReference": {     object (TableReference)   },   "snapshotTime": string } ``` |

| Fields | |
| --- | --- |
| `baseTableReference` | `object (TableReference)`  Required. Reference describing the ID of the table that was snapshot. |
| `snapshotTime` | `string (Timestamp format)`  Required. The time at which the base table was snapshot. This value is reported in the JSON response using RFC3339 format. |

## CloneDefinition

Information about base table and clone time of a table clone.

| JSON representation |
| --- |
| ``` {   "baseTableReference": {     object (TableReference)   },   "cloneTime": string } ``` |

| Fields | |
| --- | --- |
| `baseTableReference` | `object (TableReference)`  Required. Reference describing the ID of the table that was cloned. |
| `cloneTime` | `string (Timestamp format)`  Required. The time at which the base table was cloned. This value is reported in the JSON response using RFC3339 format. |

## TableConstraints

The TableConstraints defines the primary key and foreign key.

| JSON representation |
| --- |
| ``` {   "primaryKey": {     object (PrimaryKey)   },   "foreignKeys": [     {       object (ForeignKey)     }   ] } ``` |

| Fields | |
| --- | --- |
| `primaryKey` | `object (PrimaryKey)`  Optional. Represents a primary key constraint on a table's columns. Present only if the table has a primary key. The primary key is not enforced. |
| `foreignKeys[]` | `object (ForeignKey)`  Optional. Present only if the table has a foreign key. The foreign key is not enforced. |

## PrimaryKey

Represents the primary key constraint on a table's columns.

| JSON representation |
| --- |
| ``` {   "columns": [     string   ] } ``` |

| Fields | |
| --- | --- |
| `columns[]` | `string`  Required. The columns that are composed of the primary key constraint. |

## ForeignKey

Represents a foreign key constraint on a table's columns.

| JSON representation |
| --- |
| ``` {   "name": string,   "referencedTable": {     object (TableReference)   },   "columnReferences": [     {       object (ColumnReference)     }   ] } ``` |

| Fields | |
| --- | --- |
| `name` | `string`  Optional. Set only if the foreign key constraint is named. |
| `referencedTable` | `object (TableReference)`  Required. The table that holds the primary key and is referenced by this foreign key. |
| `columnReferences[]` | `object (ColumnReference)`  Required. The columns that compose the foreign key. |

## ColumnReference

The pair of the foreign key column and primary key column.

| JSON representation |
| --- |
| ``` {   "referencingColumn": string,   "referencedColumn": string } ``` |

| Fields | |
| --- | --- |
| `referencingColumn` | `string`  Required. The column that composes the foreign key. |
| `referencedColumn` | `string`  Required. The column in the primary key that are referenced by the referencingColumn. |

## ExternalCatalogTableOptions

Metadata about open source compatible table. The fields contained in these options correspond to Hive metastore's table-level properties.

| JSON representation |
| --- |
| ``` {   "parameters": {     string: string,     ...   },   "storageDescriptor": {     object (StorageDescriptor)   },   "connectionId": string } ``` |

| Fields | |
| --- | --- |
| `parameters` | `map (key: string, value: string)`  Optional. A map of the key-value pairs defining the parameters and properties of the open source table. Corresponds with Hive metastore table parameters. Maximum size of 4MiB. |
| `storageDescriptor` | `object (StorageDescriptor)`  Optional. A storage descriptor containing information about the physical storage of this table. |
| `connectionId` | `string`  Optional. A connection ID that specifies the credentials to be used to read external storage, such as Azure Blob, Cloud Storage, or Amazon S3. This connection is needed to read the open source table from BigQuery. The connectionId format must be either `<projectId>.<locationId>.<connectionId>` or `projects/<projectId>/locations/<locationId>/connections/<connectionId>`. |

## StorageDescriptor

Contains information about how a table's data is stored and accessed by open source query engines.

| JSON representation |
| --- |
| ``` {   "locationUri": string,   "inputFormat": string,   "outputFormat": string,   "serdeInfo": {     object (SerDeInfo)   } } ``` |

| Fields | |
| --- | --- |
| `locationUri` | `string`  Optional. The physical location of the table (e.g. `gs://spark-dataproc-data/pangea-data/case_sensitive/` or `gs://spark-dataproc-data/pangea-data/*`). The maximum length is 2056 bytes. |
| `inputFormat` | `string`  Optional. Specifies the fully qualified class name of the InputFormat (e.g. "org.apache.hadoop.hive.ql.io.orc.OrcInputFormat"). The maximum length is 128 characters. |
| `outputFormat` | `string`  Optional. Specifies the fully qualified class name of the OutputFormat (e.g. "org.apache.hadoop.hive.ql.io.orc.OrcOutputFormat"). The maximum length is 128 characters. |
| `serdeInfo` | `object (SerDeInfo)`  Optional. Serializer and deserializer information. |

## SerDeInfo

Serializer and deserializer information.

| JSON representation |
| --- |
| ``` {   "name": string,   "serializationLibrary": string,   "parameters": {     string: string,     ...   } } ``` |

| Fields | |
| --- | --- |
| `name` | `string`  Optional. Name of the SerDe. The maximum length is 256 characters. |
| `serializationLibrary` | `string`  Required. Specifies a fully-qualified class name of the serialization library that is responsible for the translation of data between table representation and the underlying low-level input and output format structures. The maximum length is 256 characters. |
| `parameters` | `map (key: string, value: string)`  Optional. Key-value pairs that define the initialization parameters for the serialization library. Maximum size 10 Kib. |

| Methods | |
| --- | --- |
| `delete` | Deletes the table specified by tableId from the dataset. |
| `get` | Gets the specified table resource by table ID. |
| `getIamPolicy` | Gets the access control policy for a resource. |
| `insert` | Creates a new, empty table in the dataset. |
| `list` | Lists all tables in the specified dataset. |
| `patch` | Updates information in an existing table. |
| `setIamPolicy` | Sets the access control policy on the specified resource. |
| `testIamPermissions` | Returns permissions that a caller has on the specified resource. |
| `update` | Updates information in an existing table. |

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-08-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-08-27 UTC."],[],[]]
