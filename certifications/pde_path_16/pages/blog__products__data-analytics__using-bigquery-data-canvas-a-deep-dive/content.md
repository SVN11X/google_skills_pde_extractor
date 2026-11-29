# Understanding BigQuery data canvas: how to easily transform data into insights with AI

Origen: https://cloud.google.com/blog/products/data-analytics/using-bigquery-data-canvas-a-deep-dive

Data Analytics

# Understanding BigQuery data canvas: how to easily transform data into insights with AI

July 3, 2024

##### Layolin Jesudhass

Global Generative AI Solutions Architect, Google

##### Christine De Sario

Customer Engineer - Data & Analytics, Google

[BigQuery data canvas](https://cloud.google.com/bigquery/docs/data-canvas), a [Gemini in BigQuery](https://cloud.google.com/gemini/docs/bigquery/overview) feature, is a revolutionary data analytics tool that simplifies the entire data analysis journey — from data discovery and preparation to analysis, visualization, and collaboration — all in one place, all within BigQuery. BigQuery data canvas leverages natural language processing to let you ask questions about your data in plain English and various other languages. This intuitive approach eliminates the need to build out complex SQL queries, making data analysis accessible to both technical and non-technical users. With data canvas, you can explore, transform, and visualize your BigQuery data without ever leaving the environment where your data resides.

In this blog, we present an overview of BigQuery data canvas and a technical walkthrough of a real-world example using the public github\_repos dataset. This dataset contains over 3TB of activity from 3M+ open-source repositories. We'll explore how to answer questions such as:

- How many commits were made to a specific repository in a year?
- Who authored the most repositories in a given year?
- How many non-authored commits were applied over time?
- Which users contributed to a specific file at a specific time?

You'll see how data canvas handles complex SQL tasks like joining tables, unnesting fields, converting timestamps, and extracting specific data elements – all from your natural language prompts. We'll even demonstrate how to generate insightful visualizations and summaries with a single click.

### **BigQuery data canvas at a glance**

At its core, BigQuery data canvas provides three key areas of functionality: You can use it to help you find data, generate SQL, and generate insights.

The three aspects of BigQuery data canvas

### **1. Find data**

Use data canvas to find data in BigQuery with a quick keyword search or a natural-language text prompt.

Start your analysis journey in BigQuery's data canvas powered by Gemini

### **2. Generate SQL**

You can also use BigQuery data canvas to write SQL code for you, also with Gemini-powered natural language prompts.

Create SQL queries for the chosen table using simple English

### **3. Create insights**

Finally, discover insights hidden within your data with a single click! Gemini automatically generates visualizations to help you understand the story your data is telling.

Gemini automatically generates visualizations to help you understand the story your data is telling.

## **BigQuery data canvas in action**

To give you a better sense of how the impact BigQuery data canvas can have in your organization, let’s take an example. Companies of all sizes, from large enterprises to small startups, can benefit from a deeper understanding of their developer team’s productivity. In this technical deep dive, we’ll show you how to use the `github_repos` public dataset with data canvas to generate valuable insights in a shareable workspace. Through this example, you’ll see how data canvas makes it easy to perform complex queries — allowing you to create SQL that joins and unnests nested fields, converts timestamps, extracts month/year from date fields, and more. With Gemini's capabilities, you can easily generate these queries and explore your data, with insightful visualizations, all using natural language.

Please note that as with many new AI products and services today, you need strong prompt engineering skills for the successful use of any LLM-enabled application. Many may perceive that out-of-the-box large language models (LLMs) are not good at generating SQL. But in our experience, with the right prompting techniques, Gemini in BigQuery via data canvas can generate complex SQL queries with the context of your data corpus. We see that data canvas determines the sorting, grouping, ordering, limiting the record count and SQL structure based on natural language queries. To learn about engineering prompts for BigQuery data canvas, check out our other blog post, BigQuery [BigQuery Data Canvas: Prompting Best Practices](https://cloud.google.com/blog/products/data-analytics/how-to-write-prompts-for-bigquery-data-canvas).

The github\_repos dataset, available in [Bigquery Public Datasets](https://console.cloud.google.com/marketplace/browse?filter=solution-type:dataset&_ga=2.191024682.1047096515.1716225156-513294481.1715880539&_gac=1.195410398.1715958789.Cj0KCQjwgJyyBhCGARIsAK8LVLNr_zRy6mIzDwi6zgXk-qSljeYmx-Sr2mEOlkqo5BOWS2csGp60OEcaAjYJEALw_wcB), is a 3TB+ dataset that contains activity on 3M+ open-source repositories about commits, watch counts, etc., in multiple tables. For this example, we want to look at [Google Cloud Platform](https://github.com/GoogleCloudPlatform) repository. As always, ensure you have the proper [IAM permissions](https://cloud.google.com/bigquery/docs/data-canvas#before_you_begin) before getting started. Along with these, ensure you have proper permissions to the data canvas and datasets to run nodes successfully. 

Exploring each of the tables within the `github_repos` dataset is easy to do with data canvas. Here, we compare datasets side-by-side, examine schema, details, and preview data, all in the same panel.

Explore tables side-by-side - examine the schema, view details, and preview data

Once you've selected your dataset, you can branch another node to query or join it with another table by hovering at the node's bottom. Arrows indicate the dataset for the next transformation node. When sharing the canvas, you can name each node for clarity. Options in the top right allow you to delete, debug, duplicate, or execute all of the nodes in a series. You can download results, or export data to Sheets or Looker Studio. You can also rate SQL suggestions, restore prior versions, and view the DAG structure in the navigation panel.

Overview of entire data canvas from end-to-end

In exploring the `github_repos` dataset, we look at four different aspects of our data. We’ll look at determining the following:

1) The number of commits made throughout a single year 

2) The number of authored repos for a given year

3) How many non-authored commits were applied throughout the years

4) Find the number of commits done by users for a given file at a given time

Below are five major examples of complex SQL queries and transformations generated by the natural language query prompts in this example workflow.

**1. Unnest specific columns and find all with Google Cloud Platform in the repo\_name**

`# prompt:  list  all columns by unnesting author and committer by prefixing the record name to all the columns. match repo name for the first entry only in the repeated column that has name like GoogleCloudPlatform. Make sure to use "%" for like`

Generated SQL:

SELECT
t1.
COMMIT
,
t1.tree,
t1.parent,
t1.author.name AS author\_name,
t1.author.email AS author\_email,
t1.author.time\_sec AS author\_time\_sec,
t1.author.tz\_offset AS author\_tz\_offset,
t1.author.date.seconds AS author\_date\_seconds,
t1.author.date.nanos AS author\_date\_nanos,
t1.committer.name AS committer\_name,
t1.committer.email AS committer\_email,
t1.committer.time\_sec AS committer\_time\_sec,
t1.committer.tz\_offset AS committer\_tz\_offset,
t1.committer.date.seconds AS committer\_date\_seconds,
t1.committer.date.nanos AS committer\_date\_nanos,
t1.subject,
t1.message,
t1.trailer,
t1.difference,
t1.difference\_truncated,
t1.repo\_name,
t1.encoding
FROM
`bigquery-public-data`.github\_repos.commits AS t1
WHERE
t1.repo\_name[
OFFSET
(0)] LIKE '%GoogleCloudPlatform%'

1

```
SELECT
```

2

```
 t1.
```

3

```
COMMIT
```

4

```
 ,
```

5

```
 t1.tree,
```

6

```
 t1.parent,
```

7

```
 t1.author.name AS author_name,
```

8

```
 t1.author.email AS author_email,
```

9

```
 t1.author.time_sec AS author_time_sec,
```

10

```
 t1.author.tz_offset AS author_tz_offset,
```

11

```
 t1.author.date.seconds AS author_date_seconds,
```

12

```
 t1.author.date.nanos AS author_date_nanos,
```

13

```
 t1.committer.name AS committer_name,
```

14

```
 t1.committer.email AS committer_email,
```

15

```
 t1.committer.time_sec AS committer_time_sec,
```

16

```
 t1.committer.tz_offset AS committer_tz_offset,
```

17

```
 t1.committer.date.seconds AS committer_date_seconds,
```

18

```
 t1.committer.date.nanos AS committer_date_nanos,
```

19

```
 t1.subject,
```

20

```
 t1.message,
```

21

```
 t1.trailer,
```

22

```
 t1.difference,
```

23

```
 t1.difference_truncated,
```

24

```
 t1.repo_name,
```

25

```
 t1.encoding
```

26

```
FROM
```

27

```
 `bigquery-public-data`.github_repos.commits AS t1
```

28

```
WHERE
```

29

```
 t1.repo_name[
```

30

```
OFFSET
```

31

```
 (0)] LIKE '%GoogleCloudPlatform%'
```

Proper un-nesting of fields under author and committer then filtering down to GoogleCloudPlatform repo

To determine which committers amended a specific file in repositories, we perform a table join to achieve the desired results as in the example below. An option is given at the bottom of each node to query or join the existing table or query results.

**2: Inner join of previous query results with** `github_repos`**.files table on repo\_name**

`# prompt: Join these data sources  on repo name and filter only for the file  "python/awwvision/redis/spec.yaml" and year 2017`

Generated SQL:

SELECT
t1.repo\_name,
t1.committer\_name,
t1.commit\_year,
t1.committer\_month\_name
FROM
`carbonfootprint-test.\_258496aad0f70ded1533d656e2d91ec72ca85379.anon5510948aef153ab43d93ee1c7e056ea8358e1faffbf610cdf152f495f349d3fb` AS t1
INNER JOIN
`bigquery-public-data`.github\_repos.files AS t2
ON
t1.repo\_name = t2.repo\_name
WHERE
t2.path = 'python/awwvision/redis/spec.yaml'
AND t1.commit\_year = 2017

1

```
SELECT
```

2

```
 t1.repo_name,
```

3

```
 t1.committer_name,
```

4

```
 t1.commit_year,
```

5

```
 t1.committer_month_name
```

6

```
FROM
```

7

```
`carbonfootprint-test._258496aad0f70ded1533d656e2d91ec72ca85379.anon5510948aef153ab43d93ee1c7e056ea8358e1faffbf610cdf152f495f349d3fb` AS t1
```

8

```
INNER JOIN
```

9

```
 `bigquery-public-data`.github_repos.files AS t2
```

10

```
ON
```

11

```
 t1.repo_name = t2.repo_name
```

12

```
WHERE
```

13

```
 t2.path = 'python/awwvision/redis/spec.yaml'
```

14

```
 AND t1.commit_year = 2017
```

Table join of query results with github\_repos.files table on repo\_name

Another prime example of using NL2SQL in data canvas is to convert data types. We need date conversions to convert the epoch time of the author date and committer dates to an actual date. Gemini understands the epoch time unit in seconds and applies the right timestamp and date functions in the right order to convert the dates correctly. We see that activity data in `github_repos` spans the years 2016 - 2022, which aligns with the results as expected.

**3. Date conversion of author date and committer date expressed in seconds**

`# prompt: convert both author and commiter date in seconds to timestamp seconds to a date. Include commit, repo, author and commiter names too`

Generated SQL:

SELECT
COMMIT
,
repo\_name,
author\_name,
committer\_name,
DATE(TIMESTAMP\_SECONDS(author\_date\_seconds)) AS author\_date,
DATE(TIMESTAMP\_SECONDS(committer\_date\_seconds)) AS committer\_date
FROM
`carbonfootprint-test.\_258496aad0f70ded1533d656e2d91ec72ca85379.anon5c5de2bd9845a56e6bf97c0ea3e27666c2afa318d8da0a3eb691a76873625eea`

1

```
SELECT
```

2

```
COMMIT
```

3

```
 ,
```

4

```
 repo_name,
```

5

```
 author_name,
```

6

```
 committer_name,
```

7

```
 DATE(TIMESTAMP_SECONDS(author_date_seconds)) AS author_date,
```

8

```
 DATE(TIMESTAMP_SECONDS(committer_date_seconds)) AS committer_date
```

9

```
FROM
```

10

```
`carbonfootprint-test._258496aad0f70ded1533d656e2d91ec72ca85379.anon5c5de2bd9845a56e6bf97c0ea3e27666c2afa318d8da0a3eb691a76873625eea`
```

Author date and committer date correctly converted from epoch time in seconds

Taking it a step further, you can see how well Gemini generates a complex query and figures out the logic based solely on what is asked. In this case, we asked it to extract the month and year from dates and to convert months in integers to the months’ actual names. This is considerably faster than creating the query by hand, and can be easily shared with other members of the team. 

**4: Extracting month and year from date types and converting months in integers to full month names.**

`# prompt: Convert months in integers to its complete month name for committer's date. List commit, repo name, author name ,committer name, author date and year , committer date and  year  for repo like 'cloud-vision’. Use "%" in like`

Generated SQL:

SELECT
t1.
COMMIT
,
t1.repo\_name,
t1.author\_name,
t1.committer\_name,
t1.author\_date,
EXTRACT(YEAR
FROM
t1.committer\_date) AS committer\_year,
EXTRACT(MONTH
FROM
t1.committer\_date) AS committer\_month,
CASE
WHEN EXTRACT(MONTH FROM t1.committer\_date) = 1 THEN 'January'
WHEN EXTRACT(MONTH
FROM
t1.committer\_date) = 2 THEN 'February'
WHEN EXTRACT(MONTH FROM t1.committer\_date) = 3 THEN 'March'
WHEN EXTRACT(MONTH
FROM
t1.committer\_date) = 4 THEN 'April'
WHEN EXTRACT(MONTH FROM t1.committer\_date) = 5 THEN 'May'
WHEN EXTRACT(MONTH
FROM
t1.committer\_date) = 6 THEN 'June'
WHEN EXTRACT(MONTH FROM t1.committer\_date) = 7 THEN 'July'
WHEN EXTRACT(MONTH
FROM
t1.committer\_date) = 8 THEN 'August'
WHEN EXTRACT(MONTH FROM t1.committer\_date) = 9 THEN 'September'
WHEN EXTRACT(MONTH
FROM
t1.committer\_date) = 10 THEN 'October'
WHEN EXTRACT(MONTH FROM t1.committer\_date) = 11 THEN 'November'
WHEN EXTRACT(MONTH
FROM
t1.committer\_date) = 12 THEN 'December'
END
AS committer\_month\_name
FROM
carbonfootprint-test.\_258496aad0f70ded1533d656e2d91ec72ca85379.anon8b5e7308ef0b4726721f5682b48ec5c51cd6137e7fae309474de23971464dd33 AS t1
WHERE
t1.repo\_name LIKE '%cloud-vision%'

1

```
SELECT
```

2

```
 t1.
```

3

```
COMMIT
```

4

```
 ,
```

5

```
 t1.repo_name,
```

6

```
 t1.author_name,
```

7

```
 t1.committer_name,
```

8

```
 t1.author_date,
```

9

```
 EXTRACT(YEAR
```

10

```
 FROM
```

11

```
   t1.committer_date) AS committer_year,
```

12

```
 EXTRACT(MONTH
```

13

```
 FROM
```

14

```
   t1.committer_date) AS committer_month,
```

15

```
 CASE
```

16

```
   WHEN EXTRACT(MONTH FROM t1.committer_date) = 1 THEN 'January'
```

17

```
   WHEN EXTRACT(MONTH
```

18

```
 FROM
```

19

```
   t1.committer_date) = 2 THEN 'February'
```

20

```
   WHEN EXTRACT(MONTH FROM t1.committer_date) = 3 THEN 'March'
```

21

```
   WHEN EXTRACT(MONTH
```

22

```
 FROM
```

23

```
   t1.committer_date) = 4 THEN 'April'
```

24

```
   WHEN EXTRACT(MONTH FROM t1.committer_date) = 5 THEN 'May'
```

25

```
   WHEN EXTRACT(MONTH
```

26

```
 FROM
```

27

```
   t1.committer_date) = 6 THEN 'June'
```

28

```
   WHEN EXTRACT(MONTH FROM t1.committer_date) = 7 THEN 'July'
```

29

```
   WHEN EXTRACT(MONTH
```

30

```
 FROM
```

31

```
   t1.committer_date) = 8 THEN 'August'
```

32

```
   WHEN EXTRACT(MONTH FROM t1.committer_date) = 9 THEN 'September'
```

33

```
   WHEN EXTRACT(MONTH
```

34

```
 FROM
```

35

```
   t1.committer_date) = 10 THEN 'October'
```

36

```
   WHEN EXTRACT(MONTH FROM t1.committer_date) = 11 THEN 'November'
```

37

```
   WHEN EXTRACT(MONTH
```

38

```
 FROM
```

39

```
   t1.committer_date) = 12 THEN 'December'
```

40

```
END
```

41

```
 AS committer_month_name
```

42

```
FROM
```

43

```
carbonfootprint-test._258496aad0f70ded1533d656e2d91ec72ca85379.anon8b5e7308ef0b4726721f5682b48ec5c51cd6137e7fae309474de23971464dd33 AS t1
```

44

```
WHERE
```

45

```
 t1.repo_name LIKE '%cloud-vision%'
```

Conversion of months expressed in integers to full month names

We also demonstrate filtering down data by specifying a specific repo\_name and examining the number of commit\_counts to this specific repository in a given year. From this, we can use NL2Chart to generate a pie chart. You’ll notice that  there’s even an option to generate a gen AI summary for your data. This goes a step further and defines key points of the chart that are not apparent at first glance. Hovering over specific parts of the chart also yields a description with the pointer tooltip. You can export this visualization  a png or looker studio or share it with others as well. You can edit chart properties as well as access a JSON output editor by clicking the edit option at the bottom of the node. 

**5: Generate visualizations and summaries on a specific repo\_name**

`# prompt: for repo name like "cloud-vision", get repo name ,counts by month  as commit_counts and year. Use “%" in like`

Generated SQL:

SELECT
t1.repo\_name,
t1.commit\_year,
t1.committer\_month\_name,
COUNT(\*) AS commit\_counts
FROM
carbonfootprint-test.\_258496aad0f70ded1533d656e2d91ec72ca85379.anon5510948aef153ab43d93ee1c7e056ea8358e1faffbf610cdf152f495f349d3fb AS t1
WHERE
t1.repo\_name LIKE '%cloud-vision%'
GROUP BY
1,
2,
3
Prompt:
Create pie chart. Show month breakdown for 2016 year.

​x

1

```
SELECT
```

2

```
 t1.repo_name,
```

3

```
 t1.commit_year,
```

4

```
 t1.committer_month_name,
```

5

```
 COUNT(*) AS commit_counts
```

6

```
FROM
```

7

```
carbonfootprint-test._258496aad0f70ded1533d656e2d91ec72ca85379.anon5510948aef153ab43d93ee1c7e056ea8358e1faffbf610cdf152f495f349d3fb AS t1
```

8

```
WHERE
```

9

```
 t1.repo_name LIKE '%cloud-vision%'
```

10

```
GROUP BY
```

11

```
 1,
```

12

```
 2,
```

13

```
 3
```

14

```
​
```

15

```
​
```

16

```
Prompt:
```

17

```
Create pie chart. Show month breakdown for 2016 year.
```

Resulting visualization:

Resulting pie chart shows the number committers over the period of a year, 2016

Finally, once you've completed designing your ETL (Extract, Transform, Load) workflow visually in DAG form with BigQuery data canvas, you can  export it to [BigQuery Colab Enterprise notebooks](https://cloud.google.com/bigquery/docs/notebooks-introduction), transitioning from a visual format to a coded notebook environment for further analysis or customization. Remember, it’s important to have the right networking parameters set up to connect to a runtime environment, so refer to this reference on [Notebooks in BQ Studio](https://cloud.google.com/bigquery/docs/create-notebooks). 

### **Streamline data analysis with BigQuery data canvas**

When dealing with extensive datasets that span various domains, it can be hard to understand the data for a new project or use case. Using data canvas can streamline this process. By simplifying data analysis through natural language-based SQL generation and visualizations, data canvas can enhance your efficiency and expedite workflows, minimizing  repetitive queries and allowing you to schedule automatic data refreshes. [BigQuery data canvas](https://cloud.google.com/bigquery/docs/data-canvas) is generally available – get started today! And for prompt engineering best practices, be sure to read our companion blog,  [BigQuery Data Canvas: Prompting Best Practices](https://cloud.google.com/blog/products/data-analytics/how-to-write-prompts-for-bigquery-data-canvas).

### **References**

- <https://cloud.google.com/gemini/docs/bigquery/set-up-gemini>
- <https://cloud.google.com/bigquery/docs/data-canvas>
- <https://cloud.google.com/bigquery/docs/create-notebooks>
- [BigQuery Data Canvas: Prompting Best Practices](https://cloud.google.com/blog/products/data-analytics/how-to-write-prompts-for-bigquery-data-canvas)

Posted in

- [Data Analytics](https://cloud.google.com/blog/products/data-analytics)
- [AI & Machine Learning](https://cloud.google.com/blog/products/ai-machine-learning)
- [Developers & Practitioners](https://cloud.google.com/blog/topics/developers-practitioners)

##### Related articles

[Data Analytics

### What’s new with Google Data Cloud

By The Google Cloud Data Analytics, BI, and Database teams • 19-minute read](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)

[Data Analytics

### Grounding agents in one context graph connecting semantic models you already trust

By Maggy Hu • 5-minute read](https://cloud.google.com/blog/products/data-analytics/expanded-semantic-model-support-in-knowledge-catalog)

[Data Analytics

### Querying Databricks Apache Iceberg Tables with the borderless Lakehouse

By Pramod Niralakeri • 5-minute read](https://cloud.google.com/blog/products/data-analytics/querying-databricks-iceberg-tables-with-google-clouds-lakehouse)

[Data Analytics

### Securely connecting Gemini Enterprise to Snowflake data

By Pankaj Bajpai • 6-minute read](https://cloud.google.com/blog/products/data-analytics/bridge-gemini-enterprise-and-snowflake-with-google-adk)
