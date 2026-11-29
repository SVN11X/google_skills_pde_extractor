# GSP1249

Origen: https://www.skills.google/paths/16/course_sessions/46967938/labs/648725

#### Checkpoints

Create BigQuery Python notebook and connect to runtime

Check my progress

/ 10

Create the cloud resource connection and grant IAM role

Check my progress

/ 10

Review images, dataset, and grant IAM role to service account

Check my progress

/ 10

Create the dataset and customer reviews table in BigQuery

Check my progress

/ 30

Create the Gemini Flash model in BigQuery

Check my progress

/ 10

Prompt Gemini to analyze customer reviews for keywords and sentiment

Check my progress

/ 20

Respond to customer reviews

Check my progress

/ 10

Create BigQuery Python notebook and connect to runtime

Check my progress

/ 10

Create the cloud resource connection and grant IAM role

Check my progress

/ 10

Review images, dataset, and grant IAM role to service account

Check my progress

/ 10

Create the dataset and customer reviews table in BigQuery

Check my progress

/ 30

Create the Gemini Flash model in BigQuery

Check my progress

/ 10

Prompt Gemini to analyze customer reviews for keywords and sentiment

Check my progress

/ 20

Respond to customer reviews

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## GSP1249

## Overview

In this lab you learn how to extract keywords and assess customer sentiment in customer reviews using BigQuery Machine Learning with remote models (Gemini Flash).

BigQuery is a fully managed, AI-ready data analytics platform that helps you maximize value from your data and is designed to be multi-engine, multi-format, and multi-cloud. One of its key features is BigQuery Machine Learning, which lets you create and run machine learning (ML) models by using [SQL queries or with Colab Enterprise notebooks](https://cloud.google.com/bigquery/docs/bqml-introduction).

[Gemini](https://deepmind.google/technologies/gemini/#introduction) is a family of generative AI models developed by Google DeepMind that is designed for multimodal use cases. The Gemini API gives you access to the [Gemini Flash model](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai).

At the end of this lab you will build a Python-based customer service application in a Colab Enterprise notebook within BigQuery, using the Gemini Flash model to respond to audio-based customer reviews.

## Objectives

In this lab, you learn how to:

- Create a Python notebook in BigQuery using Colab Enterprise.
- Create a Cloud Resource connection in BigQuery.
- Create the dataset and tables in BigQuery.
- Create the Gemini remote models in BigQuery.
- Prompt Gemini to analyze keywords and sentiment (positive, or negative) for text based customer reviews.
- Generate a report with a count of positive, and negative reviews.
- Respond to customer reviews at scale.
- Create an application for customer service representatives to respond to audio based customer reviews.

## Setup and requirements

### Before you click the Start Lab button

Read these instructions. Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources are made available to you.

This hands-on lab lets you do the lab activities in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials you use to sign in and access Google Cloud for the duration of the lab.

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).

**Note:** Use an Incognito (recommended) or private browser window to run this lab. This prevents conflicts between your personal account and the student account, which may cause extra charges incurred to your personal account.

- Time to complete the lab—remember, once you start, you cannot pause a lab.

**Note:** Use only the student account for this lab. If you use a different Google Cloud account, you may incur charges to that account.

### How to start your lab and sign in to the Google Cloud console

1. Click the **Start Lab** button. If you need to pay for the lab, a dialog opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

   - The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

   Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

   The lab spins up resources, and then opens another tab that shows the Sign in page.

   ***Tip:*** Arrange the tabs in separate windows, side-by-side.

   **Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

   {{{user\_0.username | "Username"}}}

   You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

   {{{user\_0.password | "Password"}}}

   You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

   **Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

   **Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

   - Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To access Google Cloud products and services, click the **Navigation menu** or type the service or product name in the **Search** field.

## Task 1. Create BigQuery Python notebook and connect to runtime

In this task you create a BigQuery Python notebook and connect the notebook to the runtime.

### Create the BigQuery Python notebook

1. In the Google Cloud console, on the **Navigation menu**, click **BigQuery**.
2. Click **Done** on the Welcome pop-up.
3. In the **Classic Explorer** pane, expand your project (qwiklabs-gcp-xx-xxxx) and select **Notebooks**.
4. Click **New notebook** and select **Empty notebook** from the drop-down menu.
5. Select  for the region.
6. Click **Select**.

   You will also notice that the Python notebook is added in the notebooks section of the explorer under your project.
7. Delete all of the cells that are in the notebook by clicking the trash icon that appears when you hover over each cell.

Once complete, the notebook should be blank and you are ready to move on to the next step.

### Connect to the runtime

1. In the BigQuery Notebook editor , click **Connect**.
2. In the OAuth popup window, click **Open**.
3. Click on the **Qwiklabs student ID**.

   Please wait. It may take up to 3 minutes to connect to the runtime.

   At some point, you will see the connection status update to Connected at the bottom of your browser window.

Click **Check my progress** to verify the objective.
Create BigQuery Python notebook and connect to runtime

## Task 2. Create the cloud resource connection and grant IAM role

### Create the cloud resource connection in BigQuery

In this task you create a [Cloud resource connection](https://cloud.google.com/bigquery/docs/create-cloud-resource-connection) in BigQuery, so you can work with Gemini Flash model. You will also grant the cloud resource connection's service account IAM permissions, through a role, to enable it access the Agent Platform services.

You will use the Python SDK and the Google Cloud CLI to create the resource connection. But first you need to import Python libraries and set the project\_id and region variables.

1. In the BigQuery notebook editor, click **+ Code** to create a new code cell. Add the following code:

   # Import Python libraries
   from google import genai
   from google.genai import types
   from google.cloud import bigquery
   from google.cloud import storage
   import json
   import io
   import matplotlib.pyplot as plt
   from IPython.display import HTML, display
   from IPython.display import Audio
   from pprint import pprint

This code will import the Python libraries.

2. Run this cell. The libraries are now loaded and ready to be used.
3. Create a new code cell by clicking **+ Code** and add the code below:

   import os
   PROJECT\_ID = "{{{project\_0.project\_id | PROJECT\_ID}}}"
   LOCATION = os.environ.get("GOOGLE\_CLOUD\_REGION", "global")

   **Note:** PROJECT\_ID and LOCATION are saved here as Python variables not SQL variables, therefore you can only refer to them in cells using Python code, not SQL code.
4. Run this cell. The variables for PROJECT\_ID and LOCATION are set.
5. Create a new code cell by clicking **+ Code** and add the code below:

   # Create the resource connection
   !bq mk --connection \
   --connection\_type=CLOUD\_RESOURCE \
   --location=US \
   gemini\_conn

This code will use the Google Cloud CLI command `bq mk --connection` to create the resource connection.

6. Run this cell. The resource connection is now created.
7. Click the **view actions** button next to your project id in the Classic Explorer.
8. Choose **Refresh contents**.
9. Expand **Connections** under project . Notice `us.gemini_conn` is now listed as an external connection.
10. Click **us.gemini\_conn**.
11. In the Connection info pane, **copy the service account ID** to a text file for use in the next task.

### Grant Agent Platform User role to the connection's service account

1. In the console, on the **Navigation menu**, click **IAM & Admin** > **IAM**.
2. Click **Grant Access**.
3. In the **New principals** field, enter the service account ID that you copied earlier.
4. In the Select a role field, enter **Agent Platform**, and then select **Agent Platform User** role.
5. Click **Save**.

**Note:** Newly created lab projects and user credentials can take several minutes to propagate across Google Cloud IAM. If you encounter a `403` or `IAM policy update failed` error when clicking **Save**, wait several minutes and try saving again.

The result is the service account now includes the Agent Platform User role.

Click **Check my progress** to verify the objective.
Create the cloud resource connection and grant IAM role

## Task 3. Review audio files, dataset, and grant IAM role to service account

In this task, you review the dataset and the audio files, then you grant IAM permissions to the cloud resource connection's service account.

### Review the audio files, image files, and customer reviews dataset on Cloud Storage

Before you dive into this task to grant permissions to the resource connection service account, review the dataset and the image files.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **Cloud Storage > Buckets**.
2. Click on the  Cloud Storage bucket.
3. The bucket contains the `gsp1249` folder, open the folder. You will see four items in it:

   - The `audio` folder contains all audio files you will analyze. Feel free to access the audio folder and review the audio files.
   - The `customer_reviews.csv` file is the dataset that contains the text based customer reviews.
   - The `images` folder contains an image file you will use later in this lab. Feel free to access this folder and view the image file contained within it.
   - `notebook.ipynb`, this is a copy of the notebook you are creating in this lab. Feel free to review it as needed.
   **Note:** You can use the Authenticated URL to download and review each item.

### Grant IAM Storage Object Admin role to the connection's service account

Granting IAM permissions to the resource connection's service account before you start working in BigQuery will ensure you do not encounter access denied errors when running queries.

1. Return to the root of the bucket.
2. Click **Permissions** tab.
3. Click **Grant access**.
4. In the **New principals** field, enter the service account ID you copied earlier.
5. In the Select a role field, enter **Storage Object Admin**, and select role.
6. Click **Save**.

   The result is the service account now includes the Storage Object Admin role.

Click **Check my progress** to verify the objective.
Review images, dataset, and grant IAM role to service account

## Task 4. Create the dataset, and customer reviews table in BigQuery

In this task, you create a dataset for the project, the table for customer reviews.

### Create the dataset

For the dataset you will use the following properties:

| Field | Value |
| --- | --- |
| Dataset ID | **gemini\_demo** |
| Location type | select **Multi-region** |
| Multi-region | select **US** |

1. Return to the Python notebook in BigQuery.
2. Create a new code cell by clicking **+ Code** and add the code below:

   # Create the dataset
   %%bigquery
   CREATE SCHEMA IF NOT EXISTS {{{project\_0.project\_id | PROJECT ID | disablehighlight}}}.gemini\_demo
   OPTIONS(location="US");

Notice the code starts with `%%bigquery`, this tells Python that the code immediately following this statement will be SQL code.

3. Run this cell.
4. Click the **view actions** button next to your project id in the Classic Explorer.
5. Choose **Refresh contents**.

   The result is the SQL code will create the `gemini_demo` dataset in your project residing in the US region listed underneath your project in the BigQuery Explorer.

### Create the customer reviews table with sample data

To create the customer reviews table you will use a SQL query.

1. Create a new code cell by clicking **+ Code** and add the code below:

   # Create the customer reviews table
   %%bigquery
   LOAD DATA OVERWRITE gemini\_demo.customer\_reviews
   (customer\_review\_id INT64, customer\_id INT64, location\_id INT64, review\_datetime DATETIME, review\_text STRING, social\_media\_source STRING, social\_media\_handle STRING)
   FROM FILES (
   format = 'CSV',
   uris = ['gs://{{{project\_0.project\_id | PROJECT ID | disablehighlight}}}-bucket/gsp1249/customer\_reviews.csv']);
2. Run this cell.

   The result is the `customer_reviews` table is created with sample customer review data, including the `customer_review_id`, `customer_id`, `location_id`, `review_datetime`, `review_text`, `social_media_source`, and `social_media_handle` for each review in the dataset.
3. Click the **view actions** button next to your project id in the Classic Explorer.
4. Choose **Refresh contents**.
5. In the **Classic Explorer**, navigate to the **gemini\_demo** dataset and click on the **customer\_reviews** table to review the schema and details.
6. Query the table to review records by creating a new code cell with the code below.

   # Create the customer reviews table
   %%bigquery
   SELECT \* FROM `gemini\_demo.customer\_reviews`
   ORDER BY review\_datetime
7. Run this cell.

   The result is the records are displayed from the table with all columns included.

Click **Check my progress** to verify the objective.
Create the dataset and customer reviews table in BigQuery

## Task 5. Create the Gemini Flash model in BigQuery

Now that the tables are created, you can begin to work with them. In this task, you create the Gemini Flash model in BigQuery.

1. Return to the Python notebook.
2. Create a new code cell by clicking **+ Code** and add the code below:

   # Create the customer reviews table
   %%bigquery
   CREATE OR REPLACE MODEL `gemini\_demo.gemini\_flash`
   REMOTE WITH CONNECTION `us.gemini\_conn`
   OPTIONS (endpoint = '{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id | disablehighlight}}}')
3. Run this cell.

   The result is the `gemini_flash` model is created and you see it added to the `gemini_demo` dataset, in the models section.
4. Click the **view actions** button next to your project id in the Classic Explorer.
5. Choose **Refresh contents**.
6. In the **Classic Explorer**, navigate to the **gemini\_demo** dataset and click on the **gemini\_flash** model and review the details and schema.

Click **Check my progress** to verify the objective.
Create the Gemini Flash model in BigQuery

## Task 6. Prompt Gemini to analyze customer reviews for keywords and sentiment

In this task, you will use Gemini Flash model to analyze each customer review for sentiment, either positive or negative.

### Analyze the customer reviews for positive and negative sentiment

1. Create a new code cell by clicking **+ Code** and add the code below:

   # Create the sentiment analysis table
   %%bigquery
   CREATE OR REPLACE TABLE
   `gemini\_demo.customer\_reviews\_analysis` AS (
   SELECT ml\_generate\_text\_llm\_result, social\_media\_source, review\_text, customer\_id, location\_id, review\_datetime
   FROM
   ML.GENERATE\_TEXT(
   MODEL `gemini\_demo.gemini\_flash`,
   (
   SELECT social\_media\_source, customer\_id, location\_id, review\_text, review\_datetime, CONCAT(
   'Classify the sentiment of the following text as positive or negative.',
   review\_text, "In your response don't include the sentiment explanation. Remove all extraneous information from your response, it should be a boolean response either positive or negative.") AS prompt
   FROM `gemini\_demo.customer\_reviews`
   ),
   STRUCT(
   0.2 AS temperature, TRUE AS flatten\_json\_output)));
2. Run this cell.

   This query takes customer reviews from the `customer_reviews` table, constructs the prompt, and then uses these with the `gemini_flash` model to classify the sentiment of each review. The results are then stored in a new table `customer_reviews_analysis` so that you may use it later for further analysis.

   Please wait. The model takes approximately 30 seconds to process the customer review records.

   When the model is finished, the result is the `customer_reviews_analysis` table is created.
3. Click the **view actions** button next to your project id in the Classic Explorer.
4. Choose **Refresh contents**.
5. In the **Classic Explorer**, click on the **customer\_reviews\_analysis** table and review the schema and details.
6. Create a new code cell by clicking **+ Code** and add the code below:

   # Pull the first 50 records from the customer\_reviews\_analysis table
   %%bigquery
   SELECT \* FROM `gemini\_demo.customer\_reviews\_analysis`
   ORDER BY review\_datetime
7. Run this cell.

   The result is rows with the `ml_generate_text_llm_result` column (containing the sentiment analysis), the customer review text, customer id and location id.

   Take a look at some of the records. You may notice some of the results for positive and negative may not be formatted correctly, with extraneous characters like periods, or extra space. You can sanitize the records by using the view below.

### Create a view to sanitize the records

1. Create a new code cell by clicking **+ Code** and add the code below:

   # Sanitize the records within a new view
   %%bigquery
   CREATE OR REPLACE VIEW gemini\_demo.cleaned\_data\_view AS
   SELECT REPLACE(REPLACE(LOWER(ml\_generate\_text\_llm\_result), '.', ''), ' ', '') AS sentiment,
   REGEXP\_REPLACE(
   REGEXP\_REPLACE(
   REGEXP\_REPLACE(social\_media\_source, r'Google(\+|\sReviews|\sLocal|\sMy\sBusiness|\sreviews|\sMaps)?', 'Google'),
   'YELP', 'Yelp'
   ),
   r'SocialMedia1?', 'Social Media'
   ) AS social\_media\_source,
   review\_text, customer\_id, location\_id, review\_datetime
   FROM `gemini\_demo.customer\_reviews\_analysis`;
2. Run this cell.

   The code creates the view, `cleaned_data_view` and includes the sentiment results, the review text, the customer id and the location id. It then takes the sentiment result (positive or negative) and ensures that all letters are made lower case, and extraneous character like extra spaces or periods are removed. The resulting view will make it easier to do further analysis in later steps within this lab.
3. Create a new code cell by clicking **+ Code** and add the code below:

   # Pull the first 50 records from the cleaned\_data\_view view
   %%bigquery
   SELECT \* FROM `gemini\_demo.cleaned\_data\_view`
   ORDER BY review\_datetime
4. Run this cell.

   Notice that the `sentiment` column now has clean values for positive and negative reviews. You will be able to use this view in later steps to build a report.

### Create a report of positive and negative review counts

You can use Python and the Matplotlib library to create a bar chart report of the counts of positive and negative reviews.

1. Create new code cell to use the BigQuery client to query the cleaned\_data\_view for positive and negative reviews, and group the reviews by sentiment, storing the results in a dataframe.

   # Task 6.5 - Create the BigQuery client, and query the cleaned data view for positive and negative reviews, store the results in a dataframe and then show the first 10 records
   client = bigquery.Client()
   query = "SELECT sentiment, COUNT(\*) AS count FROM `gemini\_demo.cleaned\_data\_view` WHERE sentiment like 'negative%' OR sentiment like 'positive%' GROUP BY sentiment;"
   query\_job = client.query(query)
   results = query\_job.result().to\_dataframe()
   results.head(10)
2. Run this cell.

   The result of running the cell is a table output with total counts of positive and negative reviews.
3. Create a new cell to define variables for the report.

   # Define variable for the report.
   sentiment = results["sentiment"].tolist()
   count = results["count"].tolist()
4. Run this cell. There is no output.
5. Create a new cell to build the report.

   # Task 6.7 - Build the report.
   plt.bar(sentiment, count, color='skyblue')
   plt.xlabel("Sentiment")
   plt.ylabel("Total Count")
   plt.title("Bar Chart from BigQuery Data")
   plt.show()
6. Run this cell.

   The result is a bar chart with the counts of positive and negative reviews.
7. Alternatively you can build a simple, color-coded report of the counts of negative and positive sentiment using the code below:

   # Create an HTML table for the counts of negative and positive sentiment and color codes the results.
   html\_counts = f"""

   | Negative | Positive |
   | --- | --- |
   | {count[0]} | {count[1]} |

   """
   # Display the HTML tables
   display(HTML(html\_counts))

Click **Check my progress** to verify the objective.
Prompt Gemini to analyze customer reviews for keywords and sentiment

## Task 7. Respond to customer reviews

Data beans wants to experiment with customer reviews using images and audio recordings. In this section of this notebook you will use CloudStorage, BigQuery, Gemini Flash, and Python to perform sentiment analysis on customer reviews provided to data beans as images and audio files. And from the resulting analysis you will generate customer service responses to be sent back to the customer thanking them for their review and actions the coffee house can take based upon the review.

You will do this both at scale and then later with one image and audio file, so that you may learn how to create a Proof of Concept application for customer service representatives. This enables a "human-in-the-loop" strategy for the customer feedback process, where customer service representatives can take action with both the customer and individual coffee houses.

### Processing audio files at scale with JSON responses

1. Create a new cell to conduct sentiment analysis on audio files and respond to the customer.

   # Conduct sentiment analysis on audio files and respond to the customer.
   client = genai.Client(vertexai=True, project="{{{project\_0.project\_id | Project ID | disablehighlight }}}", location="{{{project\_0.default\_region | Region | disablehighlight}}}")
   model\_id = "{{{project\_0.startup\_script.gemini\_flash\_model\_id |model\_id | disablehighlight}}}"
   prompt = """
   Please provide a transcript for the audio.
   Then provide a summary for the audio.
   Then identify the keywords in the transcript.
   Be concise and short.
   Do not make up any information that is not part of the audio and do not be verbose.
   Then determine the sentiment of the audio: positive, neutral or negative.
   Also, you are a customer service representative.
   How would you respond to this customer review?
   From the customer reviews provide actions that the location can take to improve. The response and the actions should be simple, and to the point. Do not include any extraneous characters in your response.
   Answer in JSON format with five keys: transcript, summary, keywords, sentiment, response and actions. Transcript should be a string, summary should be a sting, keywords should be a list, sentiment should be a string, customer response should be a string and actions should be string.
   """
   bucket\_name = "{{{project\_0.project\_id | PROJECT ID | disablehighlight}}}-bucket"
   folder\_name = 'gsp1249/audio' # Include the trailing '/'
   def list\_mp3\_files(bucket\_name, folder\_name):
   storage\_client = storage.Client()
   bucket = storage\_client.bucket(bucket\_name)
   print('Accessing ', bucket, ' with ', storage\_client)
   blobs = bucket.list\_blobs(prefix=folder\_name)
   mp3\_files = []
   for blob in blobs:
   if blob.name.endswith('.mp3'):
   mp3\_files.append(blob.name)
   return mp3\_files
   file\_names = list\_mp3\_files(bucket\_name, folder\_name)
   if file\_names:
   print("MP3 files found:")
   print(file\_names)
   for file\_name in file\_names:
   audio\_file\_uri = f"gs://{bucket\_name}/{file\_name}"
   print('Processing file at ', audio\_file\_uri)
   audio\_file = types.Part.from\_uri(file\_uri=audio\_file\_uri, mime\_type="audio/mpeg")
   contents = [audio\_file, prompt]
   response = client.models.generate\_content(model=model\_id, contents=contents)
   print(response.text)
   else:
   print("No MP3 files found in the specified folder.")

A few key points about this cell:

- The first line initializes Agent Platform with your project ID and region, you will need to populate these values.
- The next line creates a model in BigQuery named model, based upon the Gemini Flash model.
- You then define a prompt to be used by the Gemini Flash model. The prompt effectively converts the audio file to text, then analyzes the sentiment of the text, and once the analysis is complete, creates a customer response for each file.
- You need to set your bucket as the bucket\_name string variable. Note: folder\_name is used as well for gsp1249/audio subfolder. Don't change this.
- A function called list\_mp3\_files is created identify all mp3 files within the bucket.
  Then these files are processed by the Gemini Flash model within the if statement.

2. Run this cell.

   The result is all 5 of the audio files are analysed and the output of the analysis is provided as a JSON response. The JSON response could be parsed accordingly and routed to the appropriate applications to respond to the customer or the location with actions for improvement.

### Creating an application for customer service representatives

In this section of the lab, you will learn how to create a customer service application based upon a negative review analysis. You will:

- Use the same prompt in the previous cell to analyze a single negative review.
- Generate the transcript from the negative review audio file, create the JSON object from the model output with the appropriate formatting, and save specific parts of the JSON object as Python variables, so that you can use these with HTML as part of your application.
- Generate the HTML table, load the image the customer uploaded for the review and load the audio file in the player.
- Display the HTML table, with the image and the player for the audio file.

1. Create a new cell, and enter the following code, so that you can Generate the transcript for the negative review audio file, create the JSON object, and associated variables.

   # Generate the transcript for the negative review audio file, create the JSON object, and associated variables
   audio\_file\_uri = f"gs://{bucket\_name}/{folder\_name}/data-beans\_review\_7061.mp3"
   print(audio\_file\_uri)
   audio\_file = types.Part.from\_uri(file\_uri=audio\_file\_uri, mime\_type="audio/mpeg")
   contents = [audio\_file, prompt]
   response = client.models.generate\_content(model=model\_id, contents=contents)
   print('Generating Transcript...')
   #print(response.text)
   results = response.text
   # print("your results are", results, type(results))
   print('Transcript created...')
   print('Transcript ready for analysis...')
   json\_data = results.replace('```json', '')
   json\_data = json\_data.replace('```', '')
   jason\_data = '"""' + results + '"""'
   # print(json\_data, type(json\_data))
   data = json.loads(json\_data)
   # print(data)
   transcript = data["transcript"]
   summary = data["summary"]
   sentiment = data["sentiment"]
   keywords = data["keywords"]
   response = data["response"]
   actions = data["actions"]

A few key points about this cell:

- The code in the cell will select a specific audio file from Cloud Storage (data-beans\_review\_7061.mp3).
- It then sends the file to prompt in the previous cell labeled Task 7.1 to be processed by the Gemini Flash model.
- The model's response is extracted to JSON format.
- Then the JSON data is parsed, and stores Python variables for the transcript, summary, sentiment, keywords, customer response, and actions.

2. Run the cell.

   The output is minimal, just the uri of the audio file processed and processing messages.
3. Create an HTML based table from the selected values and load the audio file containing the negative review into the player.

   # Create an HTML table (including the image) from the selected values.
   html\_string = f"""

   | customer\_id: 7061 - @coffee\_lover789 |  |
   | --- | --- |

   |  |  |
   | --- | --- |
   | {transcript} | {sentiment} feedback |
   |
   |  | |  | | --- | | {keywords[0]} | | {keywords[1]} | | {keywords[2]} | | {keywords[3]} | |
   | **Customer summary:**{summary} |
   | **Recommended actions:**{actions} |
   | **Suggested Response:**{response} |

   """
   print('The table has been created.')

A few key points about this cell:

- The code in the cell will construct an HTML table string.
- Then insert the values for the transcript, sentiment, keywords, image, summary, actions, and response into the table cells.
- The code will also apply styling to the table elements.
- When the cell is run, the output of the cell will indicate when the table has been created.

4. Look for the `<td style="padding:10px;">` tag with the `{summary}` output included. Add new line of code before this tag.
5. Paste `<td rowspan="3" style="padding: 10px;"><img src="<authenticated url here>" alt="Customer Image" style="max-width: 300px;"></td>` into this new line of code.
6. Find the Authenticated URL for the image\_7061.png file. Go to Cloud Storage, select the only bucket you have there, the images folder, and then click on the image.
7. On the resulting page, copy the Authenticated URL for the image.
8. Return to the Python notebook in BigQuery. Replace the `<authenticated url here>` with the actual Authenticated URL in the code you just pasted.
9. Run the cell.

   Again the output is minimal. Just some processing messages, indicating each step completes.
10. Create a new cell to download the audio file and load it into the player, using the code below:

# Download the audio file from Google Cloud Storage and load into the player
storage\_client = storage.Client()
bucket = storage\_client.bucket(bucket\_name)
blob = bucket.blob(f"{folder\_name}/data-beans\_review\_7061.mp3")
audio\_bytes = io.BytesIO(blob.download\_as\_bytes())
# Assuming a sample rate of 44100 Hz (common for MP3 files)
sample\_rate = 44100
print('The audio file is loaded in the player.')

A few key points about this cell:

- The code in the cell accesses the Cloud Storage bucket and retrieves the specific audio file (data-beans\_review\_7061.mp3).
- Then it downloads the file as a byte stream and determines the sample rate of the file, so that it may be played in a player directly in the notebook.
- When the cell is run, the output of the cell is a message stating the audio file is loaded into the player and ready for playback.

11. Run the cell.
12. Create a new cell and enter the code below:

# Task 7.5 - Build the mockup as output to the cell.
print('Analysis complete. Review the results below.')
display(HTML(html\_string))
display(Audio(audio\_bytes.read(), rate=sample\_rate, autoplay=True))

13. Run the cell.

This cell is where the magic happens. The display method is used to display the HTML and the Audio file loaded into the player. Review the output of the cell. It should look identical to the image below:

Click **Check my progress** to verify the objective.
Respond to customer reviews

## Congratulations!

You successfully created cloud resource connection in BigQuery. You also created a dataset, tables, and models to prompt Gemini to analyze sentiment and keywords on customer reviews. Finally, you used Gemini to analyze audio-based customer reviews to generate summaries and keywords to respond to customer reviews within a customer service application.

### Next steps / learn more

- [Introduction to BigQuery ML](https://cloud.google.com/bigquery/docs/bqml-introduction)
- [Scaling machine learning with BigQuery ML inference engine - Blog](https://cloud.google.com/blog/products/data-analytics/bigquery-ml-inference-engine-is-now-ga)
- [Gemini Models](https://deepmind.google/technologies/gemini/#introduction)
- [Generative AI](https://cloud.google.com/bigquery/docs/generative-ai-overview#generative_ai)

### Google Cloud training and certification

...helps you make the most of Google Cloud technologies. [Our classes](https://cloud.google.com/training) include technical skills and best practices to help you get up to speed quickly and continue your learning journey. We offer fundamental to advanced level training, with on-demand, live, and virtual options to suit your busy schedule. [Certifications](https://cloud.google.com/certification/) help you validate and prove your skill and expertise in Google Cloud technologies.

**Manual Last Updated on October 30, 2026**

**Lab Last Tested August 18, 2026**

Copyright 2026 Google LLC. All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next
