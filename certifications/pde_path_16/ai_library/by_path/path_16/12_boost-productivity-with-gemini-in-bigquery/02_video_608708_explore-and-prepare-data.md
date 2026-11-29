# Explore and Prepare Data

- Module: Boost Productivity with Gemini in BigQuery (`course_templates_1169`)
- Submodule: `video_608708` (kind: `video`, order: 2)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1169/video/608708, https://www.youtube.com/watch?v=fkmbLcz6Svg

## [page] Boost Productivity with Gemini in BigQuery - Explore and Prepare Data | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608708
ID: `4adc9b8994c019ff` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Explore and Prepare Data | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608708

Previous

Mark as completed
Next

## [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 0.21-123.19s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=0s
ID: `81604b8c0970c747` | Provenance: `whisper_hq`

Let's begin with data exploration and preparation. Starting a new project is exciting, but data exploration can be challenging. I often feel like a detective with a mountain of clues, but no clear direction. Let's see how Gemini and BigQuery can help. Gemini-powered tools like Insights and Table Explorer unlock valuable discoveries from data, even for non-technical users with no coding experience. Insights automatically create queries from table metadata, making data exploration a breeze. Here's how it works. Analyze metadata. Insights first scans your table's metadata, like column names and descriptions, to grasp the data's essence. Generate queries. Inspired by this metadata, Insights then creates a list of helpful queries tailored to your tables. These ready-to-use queries hold the key to unveil the hidden patterns. Explore and refine. You dive into these queries and modify them as needed. Run and analyze. You run the query, analyze the results, and uncover the insights. Cool. How about Table Explorer? Table Explorer is your visual tool to explore individual tables. Here's the process. Select fields. You can choose up to 10 fields in a table to focus on. Generate interactive cards. Table Explorer then generates interactive cards, which show the most common values to give you a quick overview. Explore and Filter. You can click on values to drill down for more specific results. Create Queries. Table Explorer automatically creates a query based on your actions. Apply. You can apply the query directly or copy it to the Query Editor for further customization and execution. Think of both Insights and Table Explorer as tour guides of your data to help you with a cold start, navigate through mountains of information, and discover hidden patterns and paths.

## [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 124.71-241.2s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=124s
ID: `5b136f28a11625a8` | Provenance: `whisper_hq`

Amazing. This also opens a door for non-technical users like Bea and her team. Equipped with the tools, they often get deeper insights from the data than we do by leveraging their field expertise. Aside from the advantages, are there any precautions I should take when using these tools? Excellent question. Remember that both tools are limited to working with single tables at a time. This means, for now, they are not capable of performing complex operations, such as joining multiple tables together. Well, that's a great start. The next real challenge lies in data preparation. It's a time-consuming and often tedious task that eats up over 60% of my time, like many other data practitioners. Can't agree more. Big Query uses Gemini to build low-code, visual, AI-augmented data preparations. Let's check out how it can be used for data cleaning and pipeline development. For data cleaning and transformation, Gemini in Big Query provides two options. First, it automatically generates suggestions on the sidebar for tasks like filtering, standardizing, and fixing missing data. You can directly apply the code if desired. Second, you can direct Gemini to perform certain tasks by using natural language prompts. For example, ask Gemini to remove duplicate rows or convert data to a specific format. How about automating a data pipeline? Gemini and BigQuery dramatically enhances ETL, Extract, Transform, Load. It uses generative AI and ML to define transformations. It also ensures data quality with rule-based logic and anomaly detection. Plus, it visualizes the data pipeline as a graph, making it easy to understand the preparation process. This speeds up the ETL development workflow. In this demo, let's see how Insights and Table Explorer in BigQuery can help you explore data.

## [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 241.86-361.72s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=241s
ID: `1ee5b5e15d811c57` | Provenance: `whisper_hq`

Let's say you're curious about the order data. Start by clicking on the table, then select Insights and Generate Insights. It might take a few minutes for BigQuery to scan the metadata and create insights. Once it's done, you'll have a list of query questions tailored to this table. Want to find out most popular menu items by quantity sold? Check out this automatically generated query code. Feel free to give it a try by clicking copy to query and then run. Here are the results. Want to rank the top three items, however, don't know how to code? No worries. Just ask Gemini to do it for you. Type in the hashtag sign, followed by a simple prompt, find top three items. Accept the code, and run it. That's it. You can bring the tab over to the left pane for a better view. Feel free to go through all these auto-generated insights, explore them, run them, and modify them to your needs. Now let's check out the other tool, Table Explorer. This one helps you dive deeper into each table. Let's say you're interested in the location table. Click on the table, then select Table Explorer, and choose the fields you want. Once you save it, you'll get an interactive card for each field showing the most common values. If you're interested in certain values, choose them, and BigQuery will automatically generate the query code for you. Then you can run and modify the code as needed. This is just a quick overview of the major features of Insights and Table Explorer. Feel free to explore more on your own. Cool. Can I try it myself? Absolutely. Here's a hands-on lab for you to explore tools like Insights and Table Explorer. Hey, Diane, up for a quick quiz before the lab? Hit me with it. What does Insights do in BigQuery? A. Automatically generates queries to explore data.

## [video_transcript] Video fkmbLcz6Svg
Source: https://www.youtube.com/watch?v=fkmbLcz6Svg
Time: 362.02-387.1s | https://www.youtube.com/watch?v=fkmbLcz6Svg&t=362s
ID: `6a3e0abb6c48769a` | Provenance: `whisper_hq`

B. Visualizes the relationships between tables. C. Automatically transforms the data format. or D, generates interactive cards for each table. Hmm, I think it's A. You got it. How can I use the help of Gemini and BigQuery to write code and solve more complex tasks? Let's tackle that topic in the next lesson.

