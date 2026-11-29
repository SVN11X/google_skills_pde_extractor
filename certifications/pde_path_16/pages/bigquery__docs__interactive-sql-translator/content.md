# Translate queries with the interactive SQL translator Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/interactive-sql-translator

- On this page
- [Before you begin](#before_you_begin)
  - [Enable SQL translations](#enable_sql_translations)
  - [Required permissions](#required_permissions)
- [Handling unsupported SQL functions with helper UDFs](#handling_unsupported_sql_functions_with_helper_udfs)
  - [Important considerations for production environments:](#important_considerations_for_production_environments)
  - [Deploying helper UDFs to your project:](#deploying_helper_udfs_to_your_project)
- [Locations](#locations)
- [Translate a query into GoogleSQL](#translate_a_query_into_standard_sql)
- [Use Gemini with the interactive SQL translator](#customize)
  - [Create and apply Gemini-enhanced translation rules](#create-apply-rules)
  - [Explain a translation](#explain_a_translation)
  - [Translate with a batch translation configuration ID](#translate_with_a_batch_translation_configuration_id)
  - [Translate with additional configurations](#translate-with-additional-configs)
  - [Configuration file size limitations](#config-limitations)
- [Troubleshoot translation errors](#troubleshoot_translation_errors)
  - [RelationNotFound or AttributeNotFound translation issues](#interactive-relation-attribute-not-found)
- [Pricing](#pricing)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Before you begin](#before_you_begin)
  - [Enable SQL translations](#enable_sql_translations)
  - [Required permissions](#required_permissions)
- [Handling unsupported SQL functions with helper UDFs](#handling_unsupported_sql_functions_with_helper_udfs)
  - [Important considerations for production environments:](#important_considerations_for_production_environments)
  - [Deploying helper UDFs to your project:](#deploying_helper_udfs_to_your_project)
- [Locations](#locations)
- [Translate a query into GoogleSQL](#translate_a_query_into_standard_sql)
- [Use Gemini with the interactive SQL translator](#customize)
  - [Create and apply Gemini-enhanced translation rules](#create-apply-rules)
  - [Explain a translation](#explain_a_translation)
  - [Translate with a batch translation configuration ID](#translate_with_a_batch_translation_configuration_id)
  - [Translate with additional configurations](#translate-with-additional-configs)
  - [Configuration file size limitations](#config-limitations)
- [Troubleshoot translation errors](#troubleshoot_translation_errors)
  - [RelationNotFound or AttributeNotFound translation issues](#interactive-relation-attribute-not-found)
- [Pricing](#pricing)
- [What's next](#whats_next)

# Translate queries with the interactive SQL translator Stay organized with collections Save and categorize content based on your preferences.

The BigQuery interactive SQL translator lets you translate queries
from other SQL dialects into GoogleSQL queries in the
[Google Cloud console](/bigquery/docs/bigquery-web-ui) or the Google Cloud CLI.
Using the interactive SQL translator helps reduce the time and effort
required to migrate workloads to BigQuery, and you can customize
translations by using the [translation rule feature](#customize).

To build a custom software integration, an automated CI/CD pipeline, or another
programmatic workflow, see the [BigQuery Migration API
guide](/bigquery/docs/api-sql-translator). For information about supported
dialects and processing locations, see [Supported SQL
dialects](/bigquery/docs/enable-sql-translations#supported_sql_dialects) and
[Locations](/bigquery/docs/enable-sql-translations#locations).

## Before you begin

Before you submit a translation job, do the following steps.

### Enable SQL translations

Enable the required API, and get the permissions needed to use a
BigQuery SQL translator. For more information, see [Enable SQL
translations](/bigquery/docs/enable-sql-translations#enable_sql_translations).

### Required permissions

To get the permissions that
you need to create translation jobs with the interactive translator, the translation API, or the batch SQL translator,
ask your administrator to grant you the
following IAM roles on the `parent` resource:

- Viewing and monitoring migration jobs:
  [MigrationWorkflow Viewer](/iam/docs/roles-permissions/bigquerymigration#bigquerymigration.viewer)  (`roles/bigquerymigration.viewer`)
- Submitting migration jobs:
  [MigrationWorkflow Editor](/iam/docs/roles-permissions/bigquerymigration#bigquerymigration.editor)  (`roles/bigquerymigration.editor`)
- Access the Cloud Storage buckets for input and files:
  Storage Object Admin (`roles/storage.objectAdmin`) - on the source and destination Cloud Storage bucket.

For more information about granting roles, see [Manage access to projects, folders, and organizations](/iam/docs/granting-changing-revoking-access).

These predefined roles contain
the permissions required to create translation jobs with the interactive translator, the translation API, or the batch SQL translator. To see the exact permissions that are
required, expand the **Required permissions** section:

#### Required permissions

The following permissions are required to create translation jobs with the interactive translator, the translation API, or the batch SQL translator:

- `bigquerymigration.workflows.create`
- `bigquerymigration.workflows.get`
- `bigquerymigration.workflows.list`
- `bigquerymigration.workflows.delete`
- `bigquerymigration.subtasks.get`
- `bigquerymigration.subtasks.list`
- `storage.objects.get`
- `storage.objects.list`
- `storage.objects.create`

You might also be able to get
these permissions
with [custom roles](/iam/docs/creating-custom-roles) or
other [predefined roles](/iam/docs/roles-overview#predefined).

To restrict specific translation workflow configurations in your organization,
such as disallowing Gemini AI suggestions or restricting
translation output types, configure
[Custom Org Policies for BigQuery Migration Service](/bigquery/docs/migration-custom-org-policies#example_constraints).

## Handling unsupported SQL functions with helper UDFs

When translating SQL from a source dialect to BigQuery, some functions
might not have a direct equivalent. To address this, the BigQuery Migration Service
(and the broader BigQuery community) provide helper user-defined
functions (UDFs) that replicate the behavior of these unsupported source dialect
functions.

These UDFs are often found in the `bqutil` public dataset, allowing translated
queries to initially reference them using the format
`bqutil.<dataset>.<function>()`. For example, `bqutil.fn.cw_count()`.

### Important considerations for production environments:

While `bqutil` offers convenient access to these helper UDFs for initial
translation and testing, direct reliance on `bqutil` for production workloads is
not recommended for several reasons:

1. Version control: The `bqutil` project hosts the latest version of these UDFs,
   which means their definitions can change over time. Relying directly on
   `bqutil` could lead to unexpected behavior or breaking changes in your
   production queries if a UDF's logic is updated.
2. Dependency isolation: Deploying UDFs to your own project isolates your
   production environment from external changes.
3. Customization: You might need to modify or optimize these UDFs to better suit
   your specific business logic or performance requirements. This is only
   possible if they are within your own project.
4. Security and governance: Your organization's security policies might restrict
   direct access to public datasets like `bqutil` for production data
   processing. Copying UDFs to your controlled environment aligns with such
   policies.

### Deploying helper UDFs to your project:

For reliable and stable production use, you should deploy these helper UDFs into
your own project and dataset. This gives you full control over their version,
customization, and access. For detailed instructions on how to deploy these
UDFs, refer to the [UDFs deployment guide on
GitHub](https://github.com/GoogleCloudPlatform/bigquery-utils/tree/master/udfs#deploying-the-udfs).
This guide provides the necessary scripts and steps to copy the UDFs into your
environment.

## Locations

The interactive SQL translator is only available in select processing
locations. For more information, see
[Locations](/bigquery/docs/enable-sql-translations#locations).

[Gemini-based translation configurations](/bigquery/docs/config-yaml-translation#ai_yaml_guidelines) are only available in specific processing locations. For more information, see [Google model endpoint locations](/vertex-ai/generative-ai/docs/learn/locations#google_model_endpoint_locations)

## Translate a query into GoogleSQL

You can translate a query with the Google Cloud console or the Google Cloud CLI.

[Console](#console)  [gcloud](#gcloud)

Follow these steps to translate a query into GoogleSQL:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the **Editor** pane, click **Tools** > **Translation settings**.
3. For **Source dialect**, select the SQL dialect that you want to translate.
4. Optional. For **Processing location**, select the location where you want the
   translation job to run. For example, if you are in Europe and you don't want
   your data to cross any location boundaries, select the `eu` region.
5. Click **Save**.
6. In the **Editor** pane, click **Tools** > **Enable SQL
   translation**.

   The **Editor** pane splits into two panes.
7. In the left pane, enter the query you want to translate.
8. Click **Translate**.

   BigQuery translates your query into GoogleSQL and
   displays it in the right pane. For example, the following screenshot shows
   translated Teradata SQL:
9. Optional: To run the translated GoogleSQL query, click **Run**.
10. Optional: To return to the SQL editor, click **More** >
    **Disable SQL translation**.

    The **Editor** pane returns to a single pane.

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

To translate a query from the Google Cloud CLI, use the
[`gcloud alpha bq translation translate` command](/sdk/gcloud/reference/alpha/bq/translation/translate):

```
gcloud alpha bq translation translate \
  --source-dialect=SOURCE_DIALECT \
  --target-dialect=TARGET_DIALECT \
  --location=LOCATION \
  --input-file=INPUT_FILE
```

Replace the following:

- `SOURCE_DIALECT`: the SQL dialect that you want to
  translate, such as `teradata`. For the supported values, see
  [Supported SQL dialects](/bigquery/docs/enable-sql-translations#supported_sql_dialects).
- `TARGET_DIALECT`: the dialect to translate the query
  into. For example, `bigquery`.
- `LOCATION`: the [location](/bigquery/docs/enable-sql-translations#locations)
  where you want the translation job to run. For example, if you are in
  Europe and you don't want your data to cross any location boundaries,
  specify the `eu` region.
- `INPUT_FILE`: the local file that contains the query
  that you want to translate.

The command prints the translated query to the gcloud CLI. To
write the translated query to a file instead, add the `--output-file` flag.

To translate a query without creating a file, pipe it through standard input
and omit the `--input-file` flag:

```
echo 'SELECT 1;' | gcloud alpha bq translation translate \
  --source-dialect=teradata \
  --target-dialect=bigquery \
  --location=us
```

To apply the customizations that you would otherwise set in **Translation
settings**, use the following flags:

- `--translation-config-files`: a comma-separated list of
  [configuration YAML files](/bigquery/docs/config-yaml-translation).
  Filenames must end with `.config.yaml`.
- `--metadata-gcs-uri`: the Cloud Storage URI of a metadata ZIP file.
- `--explanation-output-file`: a local file that receives a
  Gemini-generated explanation of the translation.

## Use Gemini with the interactive SQL translator

You can configure the interactive SQL translator to adjust how the
interactive SQL translator translates your source SQL. You can do so by
providing your own rules for use with Gemini in a YAML configuration
file, or by providing a configuration YAML file containing
SQL object metadata or object mapping information.

### Create and apply Gemini-enhanced translation rules

**Note:** To get support and provide feedback for preview features, contact
[ai-sql-translation-help@google.com](mailto:ai-sql-translation-help@google.com).

You can customize the way the interactive SQL translator
translates SQL by creating translation rules. The interactive SQL translator
adjusts its translations based on any Gemini-enhanced SQL
translation rules that you assign to it, letting you customize the translation
results based on your migration needs.

To create a Gemini-enhanced SQL translation rule, you can either
create it in the console, or create a configuration YAML file and upload it
to Cloud Storage.

[Console](#console)  [YAML](#yaml)

To create a Gemini-enhanced SQL translation rule for the input
SQL, write an input SQL query in the query editor,
then click **ASSIST** > **Customize**. ([Preview](https://cloud.google.com/products#product-launch-stages))

Similarly, to create a Gemini-enhanced SQL translation rule
for the output SQL, run an interactive translation, then click
**ASSIST** > **Customize this translation**.

When the **Customize** menu appears, continue with the following steps.

1. Use one or both of the following prompts to create a translation rule:

   - In the **Find and replace a pattern** prompt, specify a SQL
     pattern that you want to replace in the **Replace** field, and a SQL pattern
     to replace it in the **With** field.

     A SQL pattern can contain any number of statements, clauses, or functions
     in a SQL script. When you create a rule using this prompt, the Gemini
     enhanced SQL translation identifies any instances of that SQL pattern in
     the SQL query and dynamically replaces it with another SQL
     pattern. For example, you can use this prompt to create a rule that
     replaces all occurrences of `months_between (X,Y)` with `date_diff(X,Y,MONTH)`.
   - In the **Describe a change to the output** field, type
     a change to the SQL translation output in natural language.

     When you create a rule using this prompt, the Gemini-enhanced
     SQL translation identifies the request and makes the specified
     change to the SQL query.
2. Click **Preview**.
3. In the **Suggestions generated by Gemini** dialog, review the changes made by the
   Gemini-enhanced SQL translation to the SQL query based
   on your rule.
4. Optional: To add this rule for use with future translations, select the
   **Save this prompt...** checkbox.

   Rules are saved in the default configuration YAML file, or `__default.ai_config.yaml`.
   This configuration YAML file is saved to the Cloud Storage folder as
   specified in the **Translation Configuration Source Location** field in
   the [translation settings](#translate-with-additional-configs). If the
   **Translation Configuration Source Location** isn't already set, a
   folder browser appears and lets you select one. A configuration YAML
   file is subject to [configuration file size limitations](#config-limitations).
5. To apply the suggested changes to the SQL query, click **Apply**.

To create a Gemini-enhanced SQL translation rule, you can
create a Gemini-based configuration YAML file and upload
it to Cloud Storage. For more information, see
[Create a Gemini-based configuration YAML file](/bigquery/docs/config-yaml-translation#ai_yaml_guidelines).

Once you have uploaded a Gemini-enhanced SQL translation rule
and uploaded it to Cloud Storage, you can apply the rule by doing
the following:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, click **Tools** > **Translation settings**.
3. In the **Translation Configuration Source Location** field, specify the
   path to the Gemini-based YAML file stored in a Cloud Storage
   folder.
4. Click **Save**.

   Once saved, run an interactive translation. The interactive translator suggests
   changes to your translations based on the rules in your configuration YAML
   file if one is available.

If a Gemini
suggestion is available for the input based on your rule, then the
**Preview suggested changes** dialog appears and shows possible changes to
the translation input. ([Preview](https://cloud.google.com/products#product-launch-stages))

If a Gemini suggestion is available for the output based on
your rule, a notification banner appears in the code
editor. To review and apply these suggestions, do the following:

1. Click **Assist** > **View suggestions** on either side of the
   code editor to revisit the suggested changes to the corresponding query.
2. In the **Suggestions generated by Gemini** dialog, review the changes made by
   Gemini to the SQL query based on your translation rule.
3. To apply the suggested changes to the translation output, click **Apply**.

#### Update Gemini-based configuration YAML file

To update an existing configuration YAML file, do the following:

1. On the **Suggestions generated in Gemini** dialog, click **View Gemini rule config file**.
2. When the configuration editor appears, select the configuration YAML file that you
   want to edit.
3. Make the change and click **Save**.
4. Close the YAML editor by clicking **Done**.
5. Run an interactive translation to apply the updated rule.

### Explain a translation

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** With Gemini-enhanced SQL translations, you can generate text
explanation for your scripts by the Gemini model.
Gemini-enhanced SQL translations are allowed a limited
amount of Gemini usage at no charge. This usage is
sufficient for most migration projects. To request an increase to this limit,
or to get support and provide feedback for this Preview feature, contact
[ai-sql-translation-help@google.com](mailto:ai-sql-translation-help@google.com).

After running an interactive translation, you can request a
Gemini-generated text explanation. The generated text includes a
summary of the translated SQL query. Gemini also identifies
translation differences and inconsistencies between the source SQL query and the
translated GoogleSQL query.

To get Gemini-generate SQL translation explanation, do the
following:

1. To create a Gemini-generated SQL translation explanation, click **Assist**, and then click **Explain this translation**.

### Translate with a batch translation configuration ID

You can run an interactive query with the same translation configurations as
a batch translation job by providing a batch translation configuration ID.

1. In the query editor, click **Tools** > **Translation settings**.
2. In the **Translation Configuration ID** field, provide a batch translation
   configuration ID to apply the same translation configuration from a completed
   BigQuery batch migration job.

   To find a job's batch translation configuration ID, select a batch
   translation job from the **SQL translation** page, and then click the
   **Translation Configuration** tab. The batch translation configuration
   ID is listed as **Resource name**.
3. Click **Save**.

### Translate with additional configurations

You can run an interactive query with additional translation configurations
by specifying configuration YAML files
stored on a Cloud Storage folder. Translation configurations might include
SQL object metadata or object mapping information from the source database that
can improve translation quality. For example, include DDL information or schemas
from the source database to improve interactive SQL translation quality.

To specify translation configurations by providing a location to the translation
configuration source files, do the following:

1. In the query editor, click **Tools** > **Translation settings**.
2. In the **Translation Configuration Source Location** field, specify the path
   to the translation configuration files stored in a Cloud Storage folder.

   The BigQuery interactive SQL translator supports
   metadata ZIP files containing
   [translation metadata](/bigquery/docs/generate-metadata)
   and [object name mapping](/bigquery/docs/output-name-mapping#json_file_format).
   For information on how to upload files to Cloud Storage, see
   [Upload objects from a filesystem](/storage/docs/uploading-objects).
3. Click **Save**.

### Configuration file size limitations

When you use a translation configuration file with the BigQuery
interactive SQL translator, the compressed metadata file or YAML config file
must be smaller than 50 MB. If the file size exceeds 50 MB, the interactive
translator skips that configuration file during translation and produces an
error message similar to the following:

`CONFIG ERROR: Skip reading file "gs://metadata-file.zip". File size (150,000,000 bytes)
exceeds limit (50 MB).`

One method to reduce metadata file size is to use the `--database` or `--schema`
flags to only extract metadata for databases or schemas that are relevant for
the translation input queries. For more information about using these flags when
you [generate metadata files](/bigquery/docs/generate-metadata), see [Global flags](/bigquery/docs/generate-metadata#global_flags).

## Troubleshoot translation errors

The following sections describe commonly encountered errors when using the
interactive SQL translator.

### `RelationNotFound` or `AttributeNotFound` translation issues

After translating a query using the
[interactive SQL translator](/bigquery/docs/interactive-sql-translator#translate_a_query_into_standard_sql),
you might encounter a failed translation with the `RelationNotFound` or
`AttributeNotFound` error.

You can find failed translations by going to the **Translation details** page
in BigQuery in the Google Cloud console and opening the
**Log Messages** tab.

To ensure the most accurate translation, you can enter the data definition
language (DDL) statements for any tables used in a query prior to the query
itself. For example, if you want to translate the Amazon Redshift query
`select table1.field1, table2.field1 from table1, table2 where table1.id = table2.id;`,
enter the following SQL statements into the
interactive SQL translator:

```
create table schema1.table1 (id int, field1 int, field2 varchar(16));
create table schema1.table2 (id int, field1 varchar(30), field2 date);

select table1.field1, table2.field1
from table1, table2
where table1.id = table2.id;
```

#### Fix translation issues with Gemini

**Preview**

This product or feature is
subject to the "Pre-GA Offerings Terms" in the General Service Terms section
of the [Service Specific
Terms](/terms/service-terms#1).
Pre-GA products and features are available "as is" and might have limited support.
For more information, see the
[launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

**Note:** To request feedback or support for this feature, contact
[bq-edw-migration-support@google.com](mailto:bq-edw-migration-support@google.com).

To fix failed translation jobs with the `RelationNotFound` or
`AttributeNotFound` errors, you can also use Gemini to resolve these
issues:

1. In BigQuery in the Google Cloud console, go to the
   **Translation details** page and open the **Log Messages** tab.
2. Click the query that has the message `RelationNotFound` or
   `AttributeNotFound` in the **Category** column.
3. Click **Suggested fix**.
4. Click **Apply**.
5. To retranslate the query, click **Translate**.

## Pricing

There is no charge to use the interactive SQL translator. However,
storage used to store input and output files incurs the normal fees. For more
information, see [Storage pricing](https://cloud.google.com/bigquery/pricing#storage).

## What's next

Learn more about the following steps in data warehouse migration:

- [Migration overview](/bigquery/docs/migration/migration-overview)
- [Migration assessment](/bigquery/docs/migration-assessment)
- [Schema and data transfer overview](/bigquery/docs/migration/schema-data-overview)
- [Batch SQL translation](/bigquery/docs/batch-sql-translator)
- [Data pipelines](/bigquery/docs/migration/pipelines)
- [Data security and governance](/bigquery/docs/data-governance)
- [Data validation tool](https://github.com/GoogleCloudPlatform/professional-services-data-validator#data-validation-tool)

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-11-03 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-11-03 UTC."],[],[]]
