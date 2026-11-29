# Build a Data Warehouse with BigQuery: Challenge Lab

- Module: Build a Data Warehouse with BigQuery (`course_templates_624`)
- Submodule: `lab_597938` (kind: `lab`, order: 5)
- Chunks: 6 | Kinds: page
- Sources: https://www.skills.google/paths/16/course_templates/624/labs/597938

## [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `c8117ad4ffe85986` | Provenance: `extracted_page`

# GSP340

Origen: https://www.skills.google/paths/16/course_templates/624/labs/597938

#### Checkpoints

task1

Check my progress

/ 10

task2

Check my progress

/ 10

task3

Check my progress

/ 10

task4

Check my progress

/ 10

task1

Check my progress

/ 10

task2

Check my progress

/ 10

task3

Check my progress

/ 10

task4

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP340

## Overview

In a challenge lab you’re given a scenario and a set of tasks. Instead of following step-by-step instructions, you will use the skills learned from the labs in the course to figure out how to complete the tasks on your own! An automated scoring system (shown on this page) will provide feedback on whether you have completed your tasks correctly.

When you take a challenge lab, you will not be taught new Google Cloud concepts. You are expected to extend your learned skills, like changing default values and reading and researching error messages to fix your own mistakes.

To score 100% you must successfully complete all tasks within the time period!

This lab is recommended for students enrolled in the [Build a Data Warehouse with BigQuery](https://www.skills.google/course_templates/624) skill badge.

### Setup

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

## [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `f476b3035cd2b2be` | Provenance: `extracted_page`

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

**Note:**  Once the lab environment has been fully provisioned, the tasks will become visible. The tasks that are assigned to you are independent, so you are free to perform the tasks in any order you want.

## Challenge scenario

You are part of an international public health organization which is tasked with developing a machine learning model to predict the daily case count for countries during the Covid-19 pandemic. As a junior member of the Data Science team you've been assigned to use your data warehousing skills to develop a table containing the features for the machine learning model.

You are expected to have the skills and knowledge for this task, so don't expect step-by-step guides to be provided.

## Task 1

Click **Check my progress** to verify the objective.

Verify Task

## Task 2

Click **Check my progress** to verify the objective.

Verify Task

## Task 3

Click **Check my progress** to verify the objective.

Verify Task

## Task 4

## [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `300f8c27d21c302f` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.

Verify Task

## Tips and tricks

## [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `2977fe9d10f181c6` | Provenance: `extracted_page`

- **Tip 1**. Remember that if you are instructed to create table you must exclude the United Kingdom (`GBR`), Brazil (`BRA`), Canada (`CAN`) and the United States (`USA`) data.
- **Tip 2**. If you are updating the schema for a BigQuery table you can use the console to add the columns and record elements or you can use the command line `bq`utility to update the schema by providing a JSON file with all of field definitions as explained [in the BigQuery Standard SQL reference documentation.](https://cloud.google.com/bigquery/docs/managing-table-schemas#manually_adding_an_empty_column)
- **Tip 3**. The `covid19_ecdc` table in the [European Center for Disease Control COVID 19 public dataset](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=covid19_ecdc&page=dataset) contains a `population` column that you can use if you are populating the `population`column based on your task description.
- **Tip 4**. The `country_names_area` table from the [Census Bureau International public dataset](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=census_bureau_international&page=dataset) does not contain a three letter country code column, but you can join it to table provided in task description using the full text `country_name` column that exists in both tables.
- **Tip 5**. If you are updating the mobility record remember that you must select (and average) a number of records for each country and date combination so that you get a single average of each child column in the mobility record. You must join the resulting data to your working table using the same combination of country name and date that you used to group the source mobility records to ensure there is a unique mapping between the averaged source mobility table results and the records in

## [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `705222b919e2fcd7` | Provenance: `extracted_page`

your table that have a single entry for each country and date combination.
- **TIP 6**. The UNION option followed by the ALL keyword combines the results of two queries where each query lists distinct results without combining duplicate results that arise from the union into a single row.

## Congratulations!

### Earn your next skill badge

This self-paced lab is part of the [Build a Data Warehouse with BigQuery](https://www.skills.google/course_templates/624) skill badge. Completing this skill badge earns you the badge above, to recognize your achievement. Share your badge on your resume and social platforms, and announce your accomplishment using #GoogleCloudBadge.

This skill badge is part of Google Cloud’s [Data Engineer](https://cloud.google.com/learn/training/data-engineering-and-analytics#data-engineer-learning-path) learning path. If you have already completed the other skill badges in this learning path, search [the catalog](https://www.skills.google/catalog?keywords=skill%20badge) for other skill badges in which you can enroll.

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated July 29, 2026**

**Lab Last Tested July 29, 2026**

## [page] GSP340
Source: https://www.skills.google/paths/16/course_templates/624/labs/597938
ID: `9de10f5fbe981f01` | Provenance: `extracted_page`

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

