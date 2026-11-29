# Specify nested and repeated columns in table schemas Stay organized with collections Save and categorize content based on your preferences.

Origen: https://cloud.google.com/bigquery/docs/nested-repeated

- On this page
- [Define nested and repeated columns](#define_nested_and_repeated_columns)
- [Limitations](#limitations)
- [Example schema](#example_schema)
  - [Specifying the nested and repeated columns in the example](#specifying_the_nested_and_repeated_columns_in_the_example)
- [Insert data in nested columns in the example](#insert_data_in_nested_columns_in_the_example)
  - [Query nested and repeated columns](#query_nested_and_repeated_columns)
- [Modify nested and repeated columns](#modify_nested_and_repeated_columns)
- [When to use nested and repeated columns](#when_to_use_nested_and_repeated_columns)
- [Deduplicate duplicate records in a table](#deduplicate_duplicate_records_in_a_table)
- [Table security](#table_security)
- [What's next](#whats_next)

- [Home](https://docs.cloud.google.com/)
- [Documentation](https://docs.cloud.google.com/docs)
- [Data analytics](https://docs.cloud.google.com/docs/data)
- [BigQuery](https://docs.cloud.google.com/bigquery/docs)
- [Guides](https://docs.cloud.google.com/bigquery/docs/introduction)


- On this page
- [Define nested and repeated columns](#define_nested_and_repeated_columns)
- [Limitations](#limitations)
- [Example schema](#example_schema)
  - [Specifying the nested and repeated columns in the example](#specifying_the_nested_and_repeated_columns_in_the_example)
- [Insert data in nested columns in the example](#insert_data_in_nested_columns_in_the_example)
  - [Query nested and repeated columns](#query_nested_and_repeated_columns)
- [Modify nested and repeated columns](#modify_nested_and_repeated_columns)
- [When to use nested and repeated columns](#when_to_use_nested_and_repeated_columns)
- [Deduplicate duplicate records in a table](#deduplicate_duplicate_records_in_a_table)
- [Table security](#table_security)
- [What's next](#whats_next)

# Specify nested and repeated columns in table schemas Stay organized with collections Save and categorize content based on your preferences.

Nested and repeated columns let you store related data, such as a book and its
authors, in a single BigQuery table instead of in separate tables that
you join. Because BigQuery performs best with denormalized data,
these columns help you maintain relationships without the performance cost of a
normalized schema.

This document describes how to define nested and repeated columns in a table
schema, insert and modify data in them, and decide when to use them. For an
overview of table schemas, see [Specify a schema](/bigquery/docs/schemas).

## Define nested and repeated columns

To create a column with nested data, set the data type of the column to
`RECORD` in the schema. A `RECORD` can be accessed as a
[`STRUCT`](/bigquery/docs/reference/standard-sql/data-types#struct_type) type
in GoogleSQL. A `STRUCT` is a container of ordered fields.

To create a column with repeated data, set the
[mode](/bigquery/docs/schemas#modes) of the column to `REPEATED` in the schema.
A repeated field can be accessed as an
[`ARRAY`](/bigquery/docs/reference/standard-sql/data-types#array_type) type in
GoogleSQL.

A `RECORD` column can have `REPEATED` mode, which is represented as an array of
`STRUCT` types. Also, a field within a record can be repeated, which is
represented as a `STRUCT` that contains an `ARRAY`. An array cannot contain
another array directly. For more information, see
[Declaring an `ARRAY` type](/bigquery/docs/reference/standard-sql/data-types#declaring_an_array_type).

## Limitations

Nested and repeated schemas are subject to the following limitations:

**A schema cannot contain more than 15 levels of nested `RECORD` types.**
:   Columns of type `RECORD` can contain nested `RECORD` types, also called
    *child* records. The maximum nested depth limit is 15 levels. This limit is
    independent of whether the `RECORD`s are scalar or array-based (repeated).

**`RECORD` type is incompatible with `UNION`, `INTERSECT`, `EXCEPT DISTINCT`, and `SELECT DISTINCT`.**

## Example schema

The following example shows sample nested and repeated data. This table contains
information about people. It consists of the following fields:

- `id`
- `first_name`
- `last_name`
- `dob` (date of birth)
- `addresses` (a nested and repeated field)
  - `addresses.status` (current or previous)
  - `addresses.address`
  - `addresses.city`
  - `addresses.state`
  - `addresses.zip`
  - `addresses.numberOfYears` (years at the address)

The JSON data file would look like the following. Notice that the addresses
column contains an array of values (indicated by `[ ]`). The multiple addresses
in the array are the repeated data. The multiple fields within each address are
the nested data.

```
{"id":"1","first_name":"John","last_name":"Doe","dob":"1968-01-22","addresses":[{"status":"current","address":"123 First Avenue","city":"Seattle","state":"WA","zip":"11111","numberOfYears":"1"},{"status":"previous","address":"456 Main Street","city":"Portland","state":"OR","zip":"22222","numberOfYears":"5"}]}
{"id":"2","first_name":"Jane","last_name":"Doe","dob":"1980-10-16","addresses":[{"status":"current","address":"789 Any Avenue","city":"New York","state":"NY","zip":"33333","numberOfYears":"2"},{"status":"previous","address":"321 Main Street","city":"Hoboken","state":"NJ","zip":"44444","numberOfYears":"3"}]}
```

The schema for this table looks like the following:

```
[
    {
        "name": "id",
        "type": "STRING",
        "mode": "NULLABLE"
    },
    {
        "name": "first_name",
        "type": "STRING",
        "mode": "NULLABLE"
    },
    {
        "name": "last_name",
        "type": "STRING",
        "mode": "NULLABLE"
    },
    {
        "name": "dob",
        "type": "DATE",
        "mode": "NULLABLE"
    },
    {
        "name": "addresses",
        "type": "RECORD",
        "mode": "REPEATED",
        "fields": [
            {
                "name": "status",
                "type": "STRING",
                "mode": "NULLABLE"
            },
            {
                "name": "address",
                "type": "STRING",
                "mode": "NULLABLE"
            },
            {
                "name": "city",
                "type": "STRING",
                "mode": "NULLABLE"
            },
            {
                "name": "state",
                "type": "STRING",
                "mode": "NULLABLE"
            },
            {
                "name": "zip",
                "type": "STRING",
                "mode": "NULLABLE"
            },
            {
                "name": "numberOfYears",
                "type": "STRING",
                "mode": "NULLABLE"
            }
        ]
    }
]
```

### Specifying the nested and repeated columns in the example

To create a new table with the previous nested and repeated columns, select one
of the following options:

[Console](#console)  [SQL](#sql)  [bq](#bq)  [Go](#go)  [Java](#java)  [Node.js](#node.js)  [Python](#python)

Specify the nested and repeated `addresses` column:

1. In the Google Cloud console, open the BigQuery page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the left pane, click explore **Explorer**:

   If you don't see the left pane, click last\_page **Expand left pane** to open the pane.
3. In the **Explorer** pane, expand your project, click **Datasets**, and
   then select a dataset.
4. In the details pane, click add\_box
   **Create table**.
5. On the **Create table** page, specify the following details:

   - For **Source**, in the **Create table from** field, select **Empty
     table**.
   - In the **Destination** section, specify the following fields:

     - For **Dataset**, select the dataset in which you want to create the
       table.
     - For **Table**, enter the name of the table that you want to create.
   - For **Schema**, click
     add\_box
     **Add field** and enter the following table schema:

     - For **Field name**, enter `addresses`.
     - For **Type**, select **RECORD**.
     - For **Mode**, choose **REPEATED**.
     - Specify the following fields for a nested field:

       - In the **Field name** field, enter `status`.
       - For **Type**, choose **STRING**.
       - For **Mode**, leave the value set to **NULLABLE**.
       - Click add\_box
         **Add field** to add the following fields:

         | Field name | Type | Mode |
         | --- | --- | --- |
         | `address` | `STRING` | `NULLABLE` |
         | `city` | `STRING` | `NULLABLE` |
         | `state` | `STRING` | `NULLABLE` |
         | `zip` | `STRING` | `NULLABLE` |
         | `numberOfYears` | `STRING` | `NULLABLE` |

       Alternatively, click **Edit as text** and specify the schema as a
       JSON array.

Use the
[`CREATE TABLE` statement](/bigquery/docs/reference/standard-sql/data-definition-language#create_table_statement).
Specify the schema using the
[column](/bigquery/docs/reference/standard-sql/data-definition-language#column_name_and_column_schema)
option:

1. In the Google Cloud console, go to the **BigQuery** page.

   [Go to BigQuery](https://console.cloud.google.com/bigquery)
2. In the query editor, enter the following statement:

   ```
   CREATE TABLE IF NOT EXISTS mydataset.mytable (
     id STRING,
     first_name STRING,
     last_name STRING,
     dob DATE,
     addresses
       ARRAY<
         STRUCT<
           status STRING,
           address STRING,
           city STRING,
           state STRING,
           zip STRING,
           numberOfYears STRING>>
   ) OPTIONS (
       description = 'Example name and addresses table');
   ```
3. Click play\_circle **Run**.

For more information about how to run queries, see [Run an interactive query](/bigquery/docs/running-queries#queries).

To specify the nested and repeated `addresses` column in a JSON schema file,
use a text editor to create a new file. Paste in the example schema
definition shown above.

After you create your JSON schema file, you can provide it through the
bq command-line tool. For more information, see
[Using a JSON schema file](/bigquery/docs/schemas#using_a_json_schema_file).

Before trying this sample, follow the Go setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Go API
reference documentation](https://godoc.org/cloud.google.com/go/bigquery).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
import (
	"context"
	"fmt"
	"io"

	"cloud.google.com/go/bigquery"
)

// createTableComplexSchema demonstrates creating a BigQuery table and specifying a complex schema that includes
// an array of Struct types.
func createTableComplexSchema(w io.Writer, projectID, datasetID, tableID string) error {
	// projectID := "my-project-id"
	// datasetID := "mydatasetid"
	// tableID := "mytableid"
	ctx := context.Background()

	client, err := bigquery.NewClient(ctx, projectID)
	if err != nil {
		return fmt.Errorf("bigquery.NewClient: %v", err)
	}
	defer client.Close()

	sampleSchema := bigquery.Schema{
		{Name: "id", Type: bigquery.StringFieldType},
		{Name: "first_name", Type: bigquery.StringFieldType},
		{Name: "last_name", Type: bigquery.StringFieldType},
		{Name: "dob", Type: bigquery.DateFieldType},
		{Name: "addresses",
			Type:     bigquery.RecordFieldType,
			Repeated: true,
			Schema: bigquery.Schema{
				{Name: "status", Type: bigquery.StringFieldType},
				{Name: "address", Type: bigquery.StringFieldType},
				{Name: "city", Type: bigquery.StringFieldType},
				{Name: "state", Type: bigquery.StringFieldType},
				{Name: "zip", Type: bigquery.StringFieldType},
				{Name: "numberOfYears", Type: bigquery.StringFieldType},
			}},
	}

	metaData := &bigquery.TableMetadata{
		Schema: sampleSchema,
	}
	tableRef := client.Dataset(datasetID).Table(tableID)
	if err := tableRef.Create(ctx, metaData); err != nil {
		return err
	}
	fmt.Fprintf(w, "created table %s\n", tableRef.FullyQualifiedName())
	return nil
}
```

Before trying this sample, follow the Java setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Java API
reference documentation](/java/docs/reference/google-cloud-bigquery/latest/overview).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
import com.google.cloud.bigquery.BigQuery;
import com.google.cloud.bigquery.BigQueryException;
import com.google.cloud.bigquery.BigQueryOptions;
import com.google.cloud.bigquery.Field;
import com.google.cloud.bigquery.Field.Mode;
import com.google.cloud.bigquery.Schema;
import com.google.cloud.bigquery.StandardSQLTypeName;
import com.google.cloud.bigquery.StandardTableDefinition;
import com.google.cloud.bigquery.TableDefinition;
import com.google.cloud.bigquery.TableId;
import com.google.cloud.bigquery.TableInfo;

public class NestedRepeatedSchema {

  public static void runNestedRepeatedSchema() {
    // TODO(developer): Replace these variables before running the sample.
    String datasetName = "MY_DATASET_NAME";
    String tableName = "MY_TABLE_NAME";
    createTableWithNestedRepeatedSchema(datasetName, tableName);
  }

  public static void createTableWithNestedRepeatedSchema(String datasetName, String tableName) {
    try {
      // Initialize client that will be used to send requests. This client only needs to be created
      // once, and can be reused for multiple requests.
      BigQuery bigquery = BigQueryOptions.getDefaultInstance().getService();

      TableId tableId = TableId.of(datasetName, tableName);

      Schema schema =
          Schema.of(
              Field.of("id", StandardSQLTypeName.STRING),
              Field.of("first_name", StandardSQLTypeName.STRING),
              Field.of("last_name", StandardSQLTypeName.STRING),
              Field.of("dob", StandardSQLTypeName.DATE),
              // create the nested and repeated field
              Field.newBuilder(
                      "addresses",
                      StandardSQLTypeName.STRUCT,
                      Field.of("status", StandardSQLTypeName.STRING),
                      Field.of("address", StandardSQLTypeName.STRING),
                      Field.of("city", StandardSQLTypeName.STRING),
                      Field.of("state", StandardSQLTypeName.STRING),
                      Field.of("zip", StandardSQLTypeName.STRING),
                      Field.of("numberOfYears", StandardSQLTypeName.STRING))
                  .setMode(Mode.REPEATED)
                  .build());

      TableDefinition tableDefinition = StandardTableDefinition.of(schema);
      TableInfo tableInfo = TableInfo.newBuilder(tableId, tableDefinition).build();

      bigquery.create(tableInfo);
      System.out.println("Table with nested and repeated schema created successfully");
    } catch (BigQueryException e) {
      System.out.println("Table was not created. \n" + e.toString());
    }
  }
}
```

Before trying this sample, follow the Node.js setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Node.js API
reference documentation](https://googleapis.dev/nodejs/bigquery/latest/index.html).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
// Import the Google Cloud client library and create a client
const {BigQuery} = require('@google-cloud/bigquery');
const bigquery = new BigQuery();

async function nestedRepeatedSchema() {
  // Creates a new table named "my_table" in "my_dataset"
  // with nested and repeated columns in schema.

  /**
   * TODO(developer): Uncomment the following lines before running the sample.
   */
  // const datasetId = "my_dataset";
  // const tableId = "my_table";
  // const schema = [
  //   {name: 'Name', type: 'STRING', mode: 'REQUIRED'},
  //   {
  //     name: 'Addresses',
  //     type: 'RECORD',
  //     mode: 'REPEATED',
  //     fields: [
  //       {name: 'Address', type: 'STRING'},
  //       {name: 'City', type: 'STRING'},
  //       {name: 'State', type: 'STRING'},
  //       {name: 'Zip', type: 'STRING'},
  //     ],
  //   },
  // ];

  // For all options, see https://cloud.google.com/bigquery/docs/reference/v2/tables#resource
  const options = {
    schema: schema,
    location: 'US',
  };

  // Create a new table in the dataset
  const [table] = await bigquery
    .dataset(datasetId)
    .createTable(tableId, options);

  console.log(`Table ${table.id} created.`);
}
```

Before trying this sample, follow the Python setup instructions in the
[BigQuery quickstart using
client libraries](/bigquery/docs/quickstarts/quickstart-client-libraries).
For more information, see the
[BigQuery Python API
reference documentation](/python/docs/reference/bigquery/latest).

To authenticate to BigQuery, set up Application Default Credentials.
For more information, see
[Set up authentication for client libraries](/bigquery/docs/authentication#client-libs).

```
from google.cloud import bigquery

client = bigquery.Client()

# TODO(dev): Change table_id to the full name of the table you want to create.
table_id = "your-project.your_dataset.your_table_name"

schema = [
    bigquery.SchemaField("id", "STRING", mode="NULLABLE"),
    bigquery.SchemaField("first_name", "STRING", mode="NULLABLE"),
    bigquery.SchemaField("last_name", "STRING", mode="NULLABLE"),
    bigquery.SchemaField("dob", "DATE", mode="NULLABLE"),
    bigquery.SchemaField(
        "addresses",
        "RECORD",
        mode="REPEATED",
        fields=[
            bigquery.SchemaField("status", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("address", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("city", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("state", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("zip", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("numberOfYears", "STRING", mode="NULLABLE"),
        ],
    ),
]
table = bigquery.Table(table_id, schema=schema)
table = client.create_table(table)  # API request

print(f"Created table {table.project}.{table.dataset_id}.{table.table_id}.")
```

## Insert data in nested columns in the example

Use the following queries to insert nested data records into tables that have `RECORD` data type columns.

**Example 1**

```
INSERT INTO mydataset.mytable (id,
first_name,
last_name,
dob,
addresses) values ("1","Johnny","Dawn","1969-01-22",
    ARRAY<
      STRUCT<
        status STRING,
        address STRING,
        city STRING,
        state STRING,
        zip STRING,
        numberOfYears STRING>>
      [("current","123 First Avenue","Seattle","WA","11111","1")])
```

**Example 2**

```
INSERT INTO mydataset.mytable (id,
first_name,
last_name,
dob,
addresses) values ("1","Johnny","Dawn","1969-01-22",[("current","123 First Avenue","Seattle","WA","11111","1")])
```

### Query nested and repeated columns

To select the value of an `ARRAY` at a specific position, use an [array subscript
operator](/bigquery/docs/reference/standard-sql/operators#array_subscript_operator).
To access elements in a `STRUCT`, use the
[dot operator](/bigquery/docs/reference/standard-sql/operators#field_access_operator).
The following example selects the first name, last name, and first address
listed in the `addresses` field:

```
SELECT
  first_name,
  last_name,
  addresses[offset(0)].address
FROM
  mydataset.mytable;
```

The result is the following:

```
+------------+-----------+------------------+
| first_name | last_name | address          |
+------------+-----------+------------------+
| John       | Doe       | 123 First Avenue |
| Jane       | Doe       | 789 Any Avenue   |
+------------+-----------+------------------+
```

To extract all elements of an `ARRAY`, use the
[`UNNEST` operator](/bigquery/docs/reference/standard-sql/query-syntax#unnest_operator)
with a [`CROSS JOIN`](/bigquery/docs/reference/standard-sql/query-syntax#cross_join).
The following example selects the first name, last name, address, and state for
all addresses not located in New York:

```
SELECT
  first_name,
  last_name,
  a.address,
  a.state
FROM
  mydataset.mytable CROSS JOIN UNNEST(addresses) AS a
WHERE
  a.state != 'NY';
```

The result is the following:

```
+------------+-----------+------------------+-------+
| first_name | last_name | address          | state |
+------------+-----------+------------------+-------+
| John       | Doe       | 123 First Avenue | WA    |
| John       | Doe       | 456 Main Street  | OR    |
| Jane       | Doe       | 321 Main Street  | NJ    |
+------------+-----------+------------------+-------+
```

## Modify nested and repeated columns

After you add a nested column or a nested and repeated column to a table's
schema definition, you can modify the column as you would any other type of
column. BigQuery natively supports several schema changes such as
adding a new nested field to a record or relaxing a nested field's mode. For
more information, see [Modifying table schemas](/bigquery/docs/managing-table-schemas).

## When to use nested and repeated columns

BigQuery performs best when your data is denormalized. Rather
than preserving a relational schema such as a star or snowflake schema,
denormalize your data and take advantage of nested and repeated columns. Nested
and repeated columns can maintain relationships without the performance impact
of preserving a relational (normalized) schema.

For example, a relational database used to track library books would likely keep
all author information in a separate table. A key such as `author_id` would be
used to link the book to the authors.

In BigQuery, you can preserve the relationship between book and
author without creating a separate author table. Instead, you create an author
column, and you nest fields within it such as the author's first name, last
name, date of birth, and so on. If a book has multiple authors, you can make the
nested author column repeated.

Suppose you have the following table `mydataset.books`:

```
+------------------+------------+-----------+
| title            | author_ids | num_pages |
+------------------+------------+-----------+
| Example Book One | [123, 789] | 487       |
| Example Book Two | [456]      | 89        |
+------------------+------------+-----------+
```

You also have the following table, `mydataset.authors`, with complete
information for each author ID:

```
+-----------+-------------+---------------+
| author_id | author_name | date_of_birth |
+-----------+-------------+---------------+
| 123       | Alex        | 01-01-1960    |
| 456       | Rosario     | 01-01-1970    |
| 789       | Kim         | 01-01-1980    |
+-----------+-------------+---------------+
```

If the tables are large, it might be resource intensive to join them regularly.
Depending on your situation, it might be beneficial to
create a single table that contains all the information:

```
CREATE TABLE mydataset.denormalized_books(
  title STRING,
  authors ARRAY<STRUCT<id INT64, name STRING, date_of_birth STRING>>,
  num_pages INT64)
AS (
  SELECT
    title,
    ARRAY_AGG(STRUCT(author_id, author_name, date_of_birth)) AS authors,
    ANY_VALUE(num_pages)
  FROM
    mydataset.books,
    UNNEST(author_ids) id
  JOIN
    mydataset.authors
    ON
      id = author_id
  GROUP BY
    title
);
```

The resulting table looks like the following:

```
+------------------+-------------------------------+-----------+
| title            | authors                       | num_pages |
+------------------+-------------------------------+-----------+
| Example Book One | [{123, Alex, 01-01-1960},     | 487       |
|                  |  {789, Kim, 01-01-1980}]      |           |
| Example Book Two | [{456, Rosario, 01-01-1970}]  | 89        |
+------------------+-------------------------------+-----------+
```

BigQuery supports loading nested and repeated data from source
formats that support object-based schemas, such as JSON files, Avro files,
Firestore export files, and Datastore export files.

## Deduplicate duplicate records in a table

The following query uses the `row_number()`
function to identify duplicate records that have the same values for
`last_name` and `first_name` in the examples used and sorts them by `dob`:

```
CREATE OR REPLACE TABLE mydataset.mytable AS (
  SELECT * except(row_num) FROM (
    SELECT *,
    row_number() over (partition by last_name, first_name order by dob) row_num
    FROM
    mydataset.mytable) temp_table
  WHERE row_num=1
)
```

## Table security

To control access to tables in BigQuery, see
[Control access to resources with IAM](/bigquery/docs/control-access-to-resources-iam).

## What's next

- To insert and update rows with nested and repeated columns, see
  [Data manipulation language syntax](/bigquery/docs/reference/standard-sql/dml-syntax).

Except as otherwise noted, the content of this page is licensed under the [Creative Commons Attribution 4.0 License](https://creativecommons.org/licenses/by/4.0/), and code samples are licensed under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0). For details, see the [Google Developers Site Policies](https://developers.google.com/site-policies). Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-10-27 UTC.


[[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-10-27 UTC."],[],[]]
