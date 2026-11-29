# Where Gemini in BigQuery processes your data Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/gemini-locations

- On this page
- [SQL editor and data canvas](#sql-editor-canvas)
  - [Specify the default organization-level or project-level location](#specify-default-location)
- [BigQuery Data Engineering Agent](#bigquery-data-engineering-agent)
- [BigQuery Data Science Agent](#bigquery-data-science-agent)
- [BigQuery data insights](#bigquery-data-insights)
- [BigQuery data preparation](#bigquery-data-preparation)
- [Limitations](#limitations)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)

Was this helpful?


- On this page
- [SQL editor and data canvas](#sql-editor-canvas)
  - [Specify the default organization-level or project-level location](#specify-default-location)
- [BigQuery Data Engineering Agent](#bigquery-data-engineering-agent)
- [BigQuery Data Science Agent](#bigquery-data-science-agent)
- [BigQuery data insights](#bigquery-data-insights)
- [BigQuery data preparation](#bigquery-data-preparation)
- [Limitations](#limitations)
- [What's next](#whats_next)

# Where Gemini in BigQuery processes your data Stay organized with collections Save and categorize content based on your preferences.

This document helps you understand where Gemini in BigQuery
processes your data. This behavior applies to the following
Gemini in BigQuery features:

- [SQL code assist](#sql-editor-canvas)
- [BigQuery Data Engineering Agent](#bigquery-data-engineering-agent)
- [BigQuery data canvas](#sql-editor-canvas)
- [BigQuery data insights](#bigquery-data-insights)
- [BigQuery data preparation](#bigquery-data-preparation)

For these features, Gemini processing occurs in the
jurisdictional boundaries of the query location, or where the
BigQuery dataset is stored. For example, if your
BigQuery query location or dataset is in the `europe-west1`
region, Gemini processing occurs in a location within the `EU`
jurisdictional boundary. This design minimizes data movement and follows data
governance best practices. For more information about restrictions on available
jurisdictions, see [Limitations](#limitations).

For most Gemini in BigQuery features, the
Gemini processing location can be controlled by an administrator
by using the **Global Default Location** setting at the project or organization
level. BigQuery users can override this global default location
by using the **Query Location** setting in BigQuery Studio. In cases
where a query location setting isn't specified in configuration settings by an
administrator or explicitly by the user in the query, Gemini in
BigQuery uses the location derived from the query being edited.
To learn more about how BigQuery determines query location see
[Run a query](/bigquery/docs/running-queries).

Gemini in BigQuery determines the jurisdiction of
`US` or `EU` based upon these controls. If a jurisdiction cannot be determined,
then the global processing location is used based upon the [Gemini serving locations](/gemini/docs/locations).

The following sections explain how you can manage where each
Gemini in BigQuery feature processes your data.

## SQL editor and data canvas

When you [generate code using the SQL editor](/bigquery/docs/write-sql-gemini),
or use [data canvas](/bigquery/docs/data-canvas) to create data analysis
workflows, Gemini in BigQuery uses the following
logic to determine the processing location:

- A BigQuery administrator can specify a default
  organization-level or project-level location. To learn how to specify a
  default location, see [Specify the default organization-level or
  project-level location](#specify-default-location).
- A BigQuery user can specify a query location in
  BigQuery Studio that overrides the administrator setting. To learn
  how to specify a default query location setting in BigQuery,
  see [Specify locations](/bigquery/docs/locations#specify_locations).
- If a dataset's location cannot be determined, or if the user's default query
  location is unspecified,BigQuery attempts to determine the
  location of the dataset or query based on the [dry
  run](/bigquery/docs/running-queries#dry-run). For example:

  - SQL editor example: If your Gemini request for
    **Transform SQL with Gemini** references a dataset in `europe-west1`,
    then Gemini processes the data in the `EU` jurisdictional
    boundary.
  - Data canvas example: If your data canvas visualizes data from a dataset
    located in `us-east4`, any Gemini in
    BigQuery analyses or suggestions are processed in the
    `US` jurisdictional boundaries.

### Specify the default organization-level or project-level location

A BigQuery administrator can specify an organization-level or
project-level default location where Gemini requests are
processed. The default location is cached for the duration of the user's session
while they are editing within the current SQL editor tab. The default location
is used when Gemini in BigQuery operations don't
explicitly specify a location and a location cannot be inferred from the
request.

For more information on configuring the default location, see [Specify global
settings](/bigquery/docs/default-configuration#global-settings).

For more information on verifying the default location configuration, see
[Retrieve configuration
settings](/bigquery/docs/default-configuration#retrieve-configuration).

## BigQuery Data Engineering Agent

The [Data Engineering Agent](/bigquery/docs/data-engineering-agent-pipelines)
supports jurisdiction-level regionalization that provides dedicated service
endpoints for the `us`, `eu`, `asia-northeast1` (Tokyo), and global regions. The
regional preference is automatically assigned based on the associated
Dataform workspace location.

When interacting with the agent in the Google Cloud console, all internal
processing—including the reasoning engine and temporary storage of conversation
context—is maintained strictly within the jurisdictional boundary defined by the
Dataform workspace region.

When interacting with the agent using the public API, select `us`, `eu`, or
`asia-northeast1` (Tokyo) to ensure that all processing, reasoning, and
downstream service calls remain within that jurisdiction. If the specified API
region does not align with the workspace region, the system returns an error.

To change your processing region, you must [create a new Dataform
repository](/dataform/docs/create-repository) and configure it to the updated
region.

## BigQuery Data Science Agent

The BigQuery Data Science Agent is available in a limited number
of Colab Enterprise regions. The region is automatically determined by
the location of your Colab Enterprise notebook. For more information,
see [Colab Enterprise
locations](/colab/docs/locations).

When you interact with the Data Science Agent in the Google Cloud console, session
data—including conversation history and temporary storage of conversation
context—is stored in the same region as your notebook. Data stored at rest in
your notebook is also stored in the notebook's location.

Gemini model requests are routed to regional or global endpoints
depending on the model version and region. This routing is dynamic and may
change as new model versions are released. For example, newer model versions may
initially use a global endpoint and expand to regional or multiple-region
endpoints over time.

For more information about data residency, see [Data
residency](/vertex-ai/generative-ai/docs/learn/data-residency).

**Note:** To opt out of using the Data Science Agent without turning off other
Gemini features, contact
[vertex-notebooks-previews-external@google.com](mailto:vertex-notebooks-previews-external@google.com)
or fill out the [Data Science Agent opt-out
form](https://forms.gle/KuTAunuLT2YmFAcs8). To learn more about how to turn off
Data Science Agent, see [Turn off Gemini in
Colab Enterprise](/colab/docs/use-data-science-agent#turn-off).

## BigQuery data insights

To generate insights using [BigQuery data
insights](/bigquery/docs/data-insights), you can run data scan operations on
selected tables and dataset resources. These scans are created in the same
location as the BigQuery dataset resource. Within the `US` or
`EU` jurisdictions, Gemini in BigQuery processing
is restricted to the jurisdiction where the scan runs. Outside of the `US` and
`EU` jurisdictions, processing runs globally. To learn about where global
Gemini global data processing takes place, see [Gemini serving locations](/gemini/docs/locations).

## BigQuery data preparation

The location where [BigQuery data
preparation](/bigquery/docs/data-prep-introduction) processes data depends upon
which data preparation feature you are using.

- For standalone data preparation, the Gemini in
  BigQuery processing location is the location where the
  BigQuery dataset is located.
- If you run data preparation as part of Dataform or
  BigQuery pipelines, then the Gemini in
  BigQuery data processing location is determined by the
  Dataform [`defaultLocation`
  setting](/dataform/docs/manage-repository#about-workflow-settings-yaml), if
  it's set. The `defaultLocation` setting also determines the
  BigQuery job location. This ensures that
  Gemini in BigQuery processing is done in the
  same jurisdictional boundaries.
- If `defaultLocation` for Dataform or the
  BigQuery pipeline that contains your data preparation is not
  set, then the Gemini in BigQuery processing
  region is determined by using the repository's [region
  setting](/dataform/docs/create-repository#repository-settings). A pipeline
  without a `defaultLocation` setting specified can run different
  BigQuery jobs in different locations based on the location of
  the tables used in pipeline nodes. As a best practice, you should set
  `defaultLocation` to ensure a consistent processing location.

## Limitations

The following limitations apply when you identify where Gemini in
BigQuery processes data:

- Gemini in BigQuery doesn't provide data
  residency for individual locations. Data processing can be specified for
  `US` and `EU` supported jurisdictions. Data outside these jurisdictions is
  processed globally.
- Gemini in BigQuery jurisdiction processing is
  only available for Gemini in BigQuery features
  that are generally available (GA). For a list of Gemini in
  BigQuery features, see [Overview of Gemini in
  BigQuery](/bigquery/docs/gemini-overview).
- Gemini in Cloud Assist chat (GCA) only supports global
  Gemini processing. You can deny access to the GCA chat panel
  by removing the `geminicloudassist.agents.invoke` Identity and Access Management (IAM)
  permission for your users. To learn more about how to create custom roles,
  see [Create and manage custom roles](/iam/docs/creating-custom-roles).

## What's next

- Read the [Gemini in BigQuery
  overview](/bigquery/docs/gemini-overview).
- Learn how to [set up Gemini in
  BigQuery](/bigquery/docs/gemini-set-up).
- Learn how to [write queries with Gemini
  assistance](/bigquery/docs/write-sql-gemini).
- Learn more about [Google Cloud
  compliance](https://cloud.google.com/compliance).
- Learn about [security, privacy, and compliance for Gemini in
  BigQuery](/bigquery/docs/gemini-security-privacy-compliance).
- Learn more about [how Gemini for Google Cloud uses your
  data](/gemini/docs/discover/data-governance).

Was this helpful?

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
