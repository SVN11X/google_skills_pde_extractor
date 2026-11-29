## Partitioning and clustering in BigQuery

Partitioning and clustering in BigQuery

Now that you understand the basics of BigQuery, you'll learn how to make it even more efficient. For a company like Cymbal, with massive datasets, running queries that scan every single piece of data can become slow and expensive, even for BigQuery. You can optimize this with two powerful techniques: partitioning and clustering.

Partitioning

Partitioning is like adding dividers to a filing cabinet. Instead of one giant drawer, you have separate sections for each year, month, or day. In BigQuery, you can partition a table based on a date or an integer column.   

Let’s examine some dummy sales data from Cymbal at a small scale.

Dummy sales transactions table (Cymbal)

transaction_date

	

customer_id

	

product_category

	

sales_amount




2025-08-01

	

CUST002

	

Headsets

	

52




2025-08-01

	

CUST002

	

Keyboards

	

186




2025-08-01

	

CUST003

	

Headsets

	

465




2025-08-01

	

CUST005

	

Headsets

	

57




2025-08-02

	

CUST003

	

Shoes

	

413




…

	

…

	

…

	

…

Partitioned views by transaction_date

Partition: 2025-08-01

transaction_date

	

customer_id

	

product_category

	

sales_amount




2025-08-01

	

CUST002

	

Headsets

	

52




2025-08-01

	

CUST002

	

Keyboards

	

186




2025-08-01

	

CUST003

	

Headsets

	

465




2025-08-01

	

CUST005

	

Headsets

	

57

Partition: 2025-08-02

transaction_date

	

customer_id

	

product_category

	

sales_amount




2025-08-02

	

CUST003

	

Shoes

	

413




2025-08-02

	

CUST002

	

Headsets

	

118




2025-08-02

	

CUST004

	

Consoles

	

455

When you run a query that filters by a specific date range, like for sales from last week, BigQuery knows it only needs to scan the partitions for those specific days. It completely ignores all the other partitions, which drastically reduces the amount of data scanned. This makes your queries faster and cheaper.

Watch the video below for a practical demonstration of partitioning.

Play video
Transcript
CONTINUE