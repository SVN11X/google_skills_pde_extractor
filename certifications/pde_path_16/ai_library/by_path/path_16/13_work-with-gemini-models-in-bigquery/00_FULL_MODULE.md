# 13. Work with Gemini Models in BigQuery

- Path: `16` | Module ID: `course_templates_1133`
- Submodules: 9 | Total chunks: 26

## Tabla de contenidos

- 00. Work with Gemini Models in BigQuery (`overview`, 1 chunks)
- 01. CRM Use Case: Social Media Sentiment Analysis (`video`, 5 chunks)
- 02. Work with AI/ML Models in BigQuery (`video`, 5 chunks)
- 03. Gemini in Action: Analyze Customer Reviews with SQL (`video`, 6 chunks)
- 04. Analyze Customer Reviews with Gemini Using SQL (`lab`, 1 chunks)
- 05. Gemini in Action: Analyze Customer Reviews with Python Notebooks (`video`, 4 chunks)
- 06. Analyze Customer Reviews with Gemini Using Python Notebooks (`lab`, 1 chunks)
- 07. Quiz (`quiz`, 1 chunks)
- 08. Reading (`document`, 2 chunks)

## 00. Work with Gemini Models in BigQuery (`overview`)
Sources: https://www.skills.google/paths/16/course_templates/1133

### [page] Work with Gemini Models in BigQuery
Source: https://www.skills.google/paths/16/course_templates/1133
ID: `a0992e8343b92a79` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery

Origen: https://www.skills.google/paths/16/course_templates/1133

Course

# Work with Gemini Models in BigQuery

3 hours

Intermediate

Updated 2 months ago

Start

42

This course demonstrates how to use AI/ML models for generative AI tasks in BigQuery. Through a practical use case involving customer relationship management, you learn the workflow of solving a business problem with Gemini models. To facilitate comprehension, the course also provides step-by-step guidance through coding solutions using both SQL queries and Python notebooks.

Earn a badge today!

## 01. CRM Use Case: Social Media Sentiment Analysis (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1133/video/648720, https://www.youtube.com/watch?v=etSDI9eM3QQ

### [page] Work with Gemini Models in BigQuery - CRM Use Case: Social Media Sentiment Analysis | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648720
ID: `b969cabc4bc9e62e` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - CRM Use Case: Social Media Sentiment Analysis | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648720

Previous

Mark as completed
Next

### [video_transcript] Video etSDI9eM3QQ
Source: https://www.youtube.com/watch?v=etSDI9eM3QQ
Time: 0.0-120.54s | https://www.youtube.com/watch?v=etSDI9eM3QQ&t=0s
ID: `757fe152fad509b4` | Provenance: `whisper_hq`

Have you ever wished you could instantly understand the true sentiments of your customers and use that feedback to create a recipe for success? Are you eager to leverage cutting-edge generative AI technologies like Gemini models to uncover hidden trends, optimize your marketing strategies, and ultimately brew up a more profitable business? If so, you're in the right place. This course starts with a use case involving social media sentiment analysis, highlighting the common challenges faced in everyday work. It then introduces the fundamental concepts and workflow for leveraging AI and ML models like Gemini to tackle these challenges. The course concludes by showcasing solutions using Gemini models in BigQuery with both SQL and Python notebooks. This caters to different user profiles, including data analysts and data scientists. Let's embark on this learning journey. Diane is a data analyst, while Tate is a data scientist. They both work for DataBeans, a digital native company which leverages data and AI technologies to solve business challenges for its clients. They have a new client called Coffee on Wheels, which sells coffee on food trucks. It's an international company operating in metropolitan cities like London, New York, San Francisco, and Tokyo. As a modern food provider, Coffee on Wheels relies heavily on the internet, particularly on social media, to grow its customer base, gain insights into consumer preferences, and customize marketing campaigns. However, the abundance and fast-paced nature of data from diverse sources makes this process complex and time-intensive. The company is facing a big challenge on how to manage customer relationships in an efficient and scalable way. To begin with, Diane and Tate need to understand the business requirements.

### [video_transcript] Video etSDI9eM3QQ
Source: https://www.youtube.com/watch?v=etSDI9eM3QQ
Time: 121.5-253.28s | https://www.youtube.com/watch?v=etSDI9eM3QQ&t=121s
ID: `583198602913f0ab` | Provenance: `whisper_hq`

They met with Bea, the manager at Coffee on Wheels. The trio collaboratively analyzed the overarching challenge and broke it down into smaller, manageable subtasks, forming a streamlined workflow. First is data ingestion. Gather customer reviews across social media platforms and process data in multiple modalities like text and images. Second is model creation. Locate and connect pre-trained AI models that are right for the job. Third is data analysis. Extract keywords, analyze sentiment, and examine images and audio from feedback. Summarize results to inform business decisions. Last is actions. Generate suitable responses to customer reviews and develop a marketing campaign based on the insights with a clearly defined target the next step is to find the right tool diane and tate outlined several critical features that the development platform must support cloud-based infrastructure seamless data to ai integration generative ai capabilities multi-modal data handling sql and python support for both users after exploring various data and ai development platforms diane and tate become interested in google cloud's tools particularly bigquery and the gemini models bigquery is google's data warehouse providing two services in one it's a fully managed storage facility to ingest store and optimize data and a fast sql based analytical engine and gemini is google's most intelligent ai it understands and creates text code images audio and video gemini models were first introduced in may 2023 and now gemini has a family of models coming in different sizes for different needs from small and efficient like gemini nano to large and powerful like gemini pro and gemini ultra gemini flash is the newest member of the family characterized by its low latency

### [video_transcript] Video etSDI9eM3QQ
Source: https://www.youtube.com/watch?v=etSDI9eM3QQ
Time: 253.28-373.84s | https://www.youtube.com/watch?v=etSDI9eM3QQ&t=253s
ID: `2061b39d21cdc7a3` | Provenance: `whisper_hq`

and cost effectiveness to stay up to date on the latest google models and their versions check out the google models list in the reading material how can you leverage the combined power of bigquery and gemini models to drive your data and ai applications beyond its robust data analytics capabilities bigquery extends its reach to artificial intelligence ai and machine learning through a built-in feature called BigQuery Machine Learning . This tool enables users to train and run AI and ML models within BigQuery. It also allows access to the remote generative AI models on Agent Platform, Google's AI platform. This means you can perform GenAI tasks in BigQuery by using pre-trained foundation models like Gemini, which is capable of processing multimodal data and generating content you can also leverage google cloud ai services through apis such as cloud natural language cloud translation and document ai they assist in solving tasks related to language understanding translation and document analysis an additional benefit is that bigquery offers both sql and python development environments allowing diane and tate to use their preferred programming languages having checked all the boxes and identified bigquery and gemini as suitable tools for development diane and tate worked together to create a demo now it's showtime in london business is booming with exceptional revenue figures and solid truck performance however customer loyalty needs attention let's dive deeper powered by gen ai technologies and gemini models this app is a game changer real-time positive and negative reviews appear on the left sourced from various social media platforms approximately 10 of the reviews are negative so let's focus on those to understand

### [video_transcript] Video etSDI9eM3QQ
Source: https://www.youtube.com/watch?v=etSDI9eM3QQ
Time: 373.84-425.86s | https://www.youtube.com/watch?v=etSDI9eM3QQ&t=373s
ID: `b7146272120dd698` | Provenance: `whisper_hq`

customer pain points bad service and long wait time are common complaints ouch that stings The app extracts keywords like bad service and long wait time, providing suggested responses to address these concerns. If not thrilled, simply refresh for alternatives till you're happy with it. But that's not all! Curious about the performance of individual trucks? Click on a truck to reveal its menu. If you spot an underperforming coffee item like Mocha Magic, you can replace it with something new with just a few clicks. And now for the most exciting part. The app can even create a marketing campaign and post it to your target audience. Isn't that incredible? Want to know how Diane and Tate built such a data-to-AI solution with Gemini and BigQuery? Find out the details in the lessons that follow.

## 02. Work with AI/ML Models in BigQuery (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1133/video/648721, https://www.youtube.com/watch?v=Z5LPDE8bodA

### [page] Work with Gemini Models in BigQuery - Work with AI/ML Models in BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648721
ID: `5bd402688b8cace0` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Work with AI/ML Models in BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648721

Previous

Mark as completed
Next

### [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 0.67-133.45s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=0s
ID: `5cf2aed42d17f0a7` | Provenance: `whisper_hq`

To get ready for creating an AI project, let's join Diane and Tate for an enlightening conceptual exploration. They first wonder what specific AI tasks can be solved with BigQuery. As mentioned in the previous lesson, BigQuery enables AI capabilities through a built-in feature called BigQuery ML. It allows you to create and run AI models by using either structured query language SQL queries, or Python code. It supports predictive AI tasks like sales forecasting and product classification, Gen AI tasks like feedback generation and marketing campaign automation, and a hybrid approach that combines both. Depending on the tasks, you can choose from various models. For prediction AI tasks, regression model for housing price prediction, classification model for spam or non-spam email, clustering models for customer segmentation, time series model like ARIMA Plus for sales or stock market forecasting, for generative AI tasks, Gemini for various content generation tasks, article summarization, text and image analysis, and translation. Note that Gemini is Google's most advanced GenAI model. It's a family of models that can handle multimodal data including text image audio video and code cloud AI services like natural language API for specific language understanding and translation API for machine translation that sounds exciting it appears the major issues encountered by Diane and Tate could be solved by combining forces with BigQuery ML and Gemini the next significant question is how the workflow to build AI and ML models in BigQuery can be split into two primary stages create and use model creation construct an AI ML model according to specific tasks model use serve the model to solve tasks to create a model you can use the sequel

### [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 133.45-259.03s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=133s
ID: `686d20752097cdae` | Provenance: `whisper_hq`

statement create model this stage comprises three iterative steps data Data preparation, perform feature preprocessing, including both structured data like those in tables and unstructured data like texts and images. Model creation, either train a BigQuery built-in ML model or refer to remote GenAI models. Model evaluation, assesses how the model performs by using the function ML.evaluate. When the evaluation falls below expectation, you can retrain or tune the model with new training data, thus restarting the iterative process. In terms of deployment, BigQuery ML supports three main types of models based on their hosting location. Local models reside within BigQuery and can be trained either internally in BigQuery or externally in Agent Platform. These built-in models mainly focus on predictive AI tasks. These include classification, like a logistic regression model, regression like a linear regression model, and time series forecasting, like an ARIMAplus model. You are recommended to start with simple options, such as logistic regression and linear regression, and use the results as a benchmark to compare against more complex models, such as deep neural networks , which take more time and computing resources to train and deploy. models, hosted an agent platform, and referenced by BigQuery. These include pre-trained GenAI models like Gemini and CloudAI services like natural language APIs. Imported models, trained anywhere and imported into BigQuery from cloud storage. For example, Open Neural Network Exchange, ONNX, TensorFlow, and XGBoost. Depending on the model type, the create model statement differs slightly local models specify the model type such as linear underscore reg in the options section

### [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 259.99-398.09s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=259s
ID: `02c6cca273a9f5bb` | Provenance: `whisper_hq`

remote models pre-trained gen ai foundation models set up the connection refer to the endpoint an endpoint is a way to interact with a deployed ml model it's essentially a url or api that allows you to send input data for example text images numerical features to the model and receive predictions or results in return remote models cloud ai apis similarly you need to establish a connection to agent platform specify the service type such as cloud ai vision imported models in addition to describing the model type like tensorflow you must provide the path where the the model is stored on Cloud Storage. You'll explore the coding examples to create a remote model using both SQL and Python in the following labs. Once the model is created, it's time to unleash its potential. The use stage unfolds in three iterative steps, model serving, model explanation, optional, and model monitoring. Get ready for the thrilling climax, model serving. Simply run a BigQuery ML function against different models, and you're all set. For predictive AI tasks, like prediction, classification, and clustering, use the ml.predict function. For time series forecasting, use ml.forecast. For generative AI tasks, like content generation, summarization, and rephrasing, use ml.generate__text. ml.understand__text is available for language analysis, and ml.translate handles machine translation. Next is model explanation, which aims to understand how each feature contributes to the predicted result. It's optional and only applicable to predictive AI models. You can use ml.explanation underscore predict for non-time series models, particularly supervised models such as regression models and DNN. while ml.explanation underscore forecast is for time series models. Finally is model monitoring.

### [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 398.09-485.28s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=398s
ID: `0f025e5833b7c29a` | Provenance: `whisper_hq`

Model monitoring in BigQuery ML focuses on data to monitor model performance. This involves comparing a model's serving data with its training data to prevent data skew and comparing new serving data with previously used serving data to prevent data drift. Commonly used functions for data monitoring include ml.describe__data, ml.validate__data__skew, and ml.validate__data__drift. Link the dots. Now you have a full workflow to create and use an AI model with BigQuery ML. Quiz time. Let's put your knowledge to the test before diving into the code. In terms of deployment, what are the major AI and ML model types in BigQuery, you can choose more than one. Local models, remote models, imported models, exported models. A, B, and C are correct. Did you get it? Take a moment to consider the difference between the models and how the SQL statement, create model, can be used to create them differently. All right, buckle up and get ready. Next, Diane and Tate will showcase their skills to build a customer relationship management application using BigQuery and Gemini.

## 03. Gemini in Action: Analyze Customer Reviews with SQL (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1133/video/648722, https://www.youtube.com/watch?v=PNsLYHr85Mw

### [page] Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with SQL | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648722
ID: `5b25918ae76d3690` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with SQL | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648722

Previous

Mark as completed
Next

### [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 0.0-127.58s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=0s
ID: `44fcd71aefc3ecbc` | Provenance: `whisper_hq`

In the previous lesson, you explored the workflow for building an AI project in BigQuery, along with the key technologies and concepts involved in the process. Now Diane, the data analyst, is excited to show you how to analyze customer reviews with Gemini using PeerSQL in BigQuery. Get ready for some SQL magic! Let's first take a quick tour of your workspace, BigQuery Studio. This nifty graphic user interface GUI will be your playground for discovering, exploring, analyzing, and predicting data in BigQuery like a pro. On the left you'll find the menu acting as your command center. In the middle meet the explorer, your project folder, and organizational guru for queries, notebooks, external connections, models, and tables. It's like a filing cabinet but way cooler and on the right behold your real workspace the place where the magic happens start a sql query whip up a python notebook or unleash your creativity with data canvas the possibilities are endless remember diane tate and b the fantastic trio who are about to conquer the challenge of customer relationship management for coffee on wheels their quest began with data ingestion model creation data analysis and finally actions ready to conquer the coffee world from a technical perspective the workflow can be broken down into a five-step pipeline establish a connection to the generative ai remote models hosted on agent platform construct a data set from multimodal data using an object table that stores unstructured data such as text and images create a remote model to reference the endpoint of the Gemini model analyze customer reviews by extracting keywords determining sentiment and producing a report take action by formulating responses to customer feedback and planning marketing campaigns let's dive into each of

### [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 127.58-259.96s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=127s
ID: `c59c39551bf31125` | Provenance: `whisper_hq`

these steps in greater detail in the previous lesson you learned that you can create three main types of AI models in BigQuery. Local, remote, and imported. The type of model you create depends on where the model is hosted. Which category do Gemini models fall into? Yes, Gemini models, like other large foundation models, are remote models trained and deployed in Agent Platform, Google's AI development platform. To use them in BigQuery, you must first establish the connection. This can be done either through the UI or code. Create the connection. In the Google Cloud console, click Add. Choose Connections to External Data Sources. Select Agent Platform Remote Models. No coding is required. Grant Permission. Specify permissions to grant access. Choose the agent platform user to allow access to all resources in agent platform for more information on roles refer to agent platform access control with iam in the reading list ready to build the multimodal data set if you have unstructured data like text and image most likely your data is saved on cloud storage use the sql statement load data from files you need to specify the file name each column the data format which in this case is the the CSV file that includes customer feedback in text, and the file location on Cloud Storage. You then upload the image data using an object table. Object tables provide a structured way to access and analyze unstructured data stored in Cloud Storage. Think of them as a magical bridge that connects BigQuery with your messy data, such as images, songs, and movies. It's like giving BigQuery superpowers to handle all kinds of unstructured multimodal data, not just structured data like the numbers in tables. What does an object table do? It stores the references to data objects in cloud storage.

### [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 259.96-383.18s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=259s
ID: `8b475831c4323098` | Provenance: `whisper_hq`

Each row represents an object, and columns contain metadata such as uniform resource identifier, URI, content type, and size. One more thing to note, object tables use access delegation so users can access the object table without directly accessing Cloud Storage, which adds an additional layer of security. Let's examine the coding. Use the SQL statement CREATE EXTERNAL TABLE with the connection you created in the previous step. Set the following options. Object metadata. Specify how BigQuery should handle metadata associated with the unstructured data objects you're accessing. URIs. Specify the Cloud Storage Paths, URIs, where your unstructured data files are located. What happens next to the unstructured data in an object table? Well, through a technology called embeddings, that data is converted to numeric vectors that represent semantic meanings. Combined with structured data, these vectors form the input for AI and ML models, enabling further tasks such as prediction or generation. want to dive deeper into embeddings check out our vector search and embeddings course in the reading list once the data is prepared you proceed to create the Gemini models currently the widely used Gemini models include Gemini Pro and Gemini flash you get a chance to try both in the labs as you have learned from the previous lesson in addition to a regular create model statement you must specify the remote connection and the endpoint that refers to the Gemini model you want to use. Diane also needs to create a Gemini vision model to process image data. Once the model is created, use it to analyze customer reviews. The ml.generate underscore text function enables you to perform generative natural language tasks using data from BigQuery standard tables or object tables.

### [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 383.18-502.02s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=383s
ID: `f08983e68a95c127` | Provenance: `whisper_hq`

This function works by sending requests to a remote BigQuery ML model like Gemini and then returning the model's response. You need to specify the model you want to use and the object table for unstructured data, if any. Use struct to define the parameters for the generation tasks. For example, prompt the instruction to the model. Customize the model's response by adjusting parameters such as topP and temperature. Top P controls the range of words considered for output, while temperature influences the randomness within that range. For more information about parameter tuning, refer to the Introduction to Agent Studio course in the reading list. Let's explore the coding examples. ml.generate underscore text. This is where the magic happens. Specify the model you want to use, which is the Gemini model you created earlier. create a prompt to tell the model to extract the keywords and set the parameters follow the same syntax for the sentiment analysis only with a different prompt this time you tell the gemini model to classify a review as either positive or negative you can also prompt to analyze the images for example providing a caption and generating keywords note that here you refer to the gemini pro vision model and draft a prompt to explain the instructions as specifically as possible after thoroughly analyzing customer reviews the next step involves taking appropriate actions using the gemini model you can create responses to customer reviews automatically to personalize the response according to your preferences you can train the model by providing it with some examples this process is known as prompt tuning three primary methods are available zero shot prompting give instructions to the model without any examples

### [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 502.02-580.21s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=502s
ID: `5589adf0abe03a55` | Provenance: `whisper_hq`

for example you could simply prompt gemini ai to generate a response to the customer review one shot prompting provide a single example of the task you can illustrate to gemini if a customer says that the coffee tastes fresh the response can be thank you for choosing us we're delighted you enjoyed our service. Few-shot prompting provide numerous examples. For instance, you can guide Gemini's responses to different customer reviews including both positive and negative comments. You'll practice prompt tuning in the lab. Last but not least, prompts can be utilized to strategize marketing campaigns. Quiz time! Unleash your knowledge. In BigQuery, Which function can be used to perform language tasks by leveraging remote GenAI models? ml.generate underscore text ml.create underscore model ml.generate underscore prompt ml.create underscore table Did you get it right? Time for some hands-on practice! Join a lab session to analyze customer reviews and uncover valuable insights with Gemini in Bigquery using SQL. Get ready for a journey of discovery.

## 04. Analyze Customer Reviews with Gemini Using SQL (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1133/labs/648723

### [page] Progress
Source: https://www.skills.google/paths/16/course_templates/1133/labs/648723
ID: `0e7f013fe6104a29` | Provenance: `extracted_page`

# Progress

Origen: https://www.skills.google/paths/16/course_templates/1133/labs/648723

### Use Case

access\_time
2 minutes

Start

[Certifications

0](/profile/badges?credential_sort=newest&credential_type=certification)
[Badges

2](/profile/badges?credential_type=skill_badge)

## Progress

---

2

## 05. Gemini in Action: Analyze Customer Reviews with Python Notebooks (`video`)
Sources: https://www.skills.google/paths/16/course_templates/1133/video/648724, https://www.youtube.com/watch?v=G4UPZOmM7hk

### [page] Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with Python Notebooks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648724
ID: `bf139330db7541b6` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with Python Notebooks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648724

Previous

Mark as completed
Next

### [video_transcript] Video G4UPZOmM7hk
Source: https://www.youtube.com/watch?v=G4UPZOmM7hk
Time: 0.0-133.58s | https://www.youtube.com/watch?v=G4UPZOmM7hk&t=0s
ID: `f17b26f561c595fd` | Provenance: `whisper_hq`

In the previous lesson, you learned how to use Gemini in BigQuery with SQL. In this lesson, Tate wants to demonstrate how to write Python to perform similar tasks. BigQuery integrates Colab Enterprise Notebooks, enabling developers to use Python directly within BigQuery without switching to a separate development environment. How do you decide between using SQL queries or Python notebooks besides personal preferences? Similarities Both methods can accomplish similar tasks in BigQuery. They both have the features offered by Google Cloud and BigQuery, such as code assistance with Gemini, autocomplete, and code management. Despite their similarities, each tool has its own unique advantages. Skillset SQL queries SQL-only users Python notebook Python users can also code in SQL with the imported BigQuery library. Flexibility Python offers greater flexibility with extensive libraries. Workflow automation Python has more control for end-to-end workflow automation. Performance SQL is highly optimized for large-scale data processing. Recommendation SQL for straightforward data analysis. Python for complex tasks and pipeline automation. Combine both in a Python notebook for data analysis and pipeline automation. Let's dive into the code. After installing the required packages, the first step is to import the Python libraries you use. From google.cloud, import BigQuery for querying data. from google.cloud import storage for uploading downloading and managing files in google cloud storage from vertexai.generative underscore models import generative model for interacting with gen ai models and import part for accessing a section of the input or output for a gen ai model import other libraries if needed like mathplotlib.pyplot as plt for data visualization

### [video_transcript] Video G4UPZOmM7hk
Source: https://www.youtube.com/watch?v=G4UPZOmM7hk
Time: 133.58-254.44s | https://www.youtube.com/watch?v=G4UPZOmM7hk&t=133s
ID: `397743e2efa6bcba` | Provenance: `whisper_hq`

You can use similar SQL code from the previous lab to build a dataset, create remote models, and analyze sentiment in the Python notebook. Tate wants to demonstrate a new task, audio analysis, by trying Gemini Flash, a new member of the Gemini family. First, create the model of Gemini Flash. Second, prompt to convert audio to scripts, summarize, decide sentiment, and generate a response. And yes, you can do all these in one prompt. Make sure to draft the prompt as specific, clear, and concise as possible. Finally, use the function mode.generateUnderscoreContent to get the results and save them in a JSON file. The result contains the transcript, summary, sentiment, and response as key value pairs in a JSON file. Recap time. In this course, you joined Diane, Tate, and Bea on their journey to solve a business challenge. They showed you how to manage customer relationships efficiently and at scale. They unlocked the secret workflow and chose Gemini Models and BigQuery on Google Cloud as their development tools. They followed a two-stage journey, model creation and model use, when they developed the AI application in BigQuery. To create a model, they use the SQL statement createModel. The specific syntax of this statement varies depending on the type of model being created, such as local, remote, or imported models. When it comes to using a generative AI model, they had several options, with ml.generate underscore text being the primary one. They specified the prompt and adjusted a few hyperparameters to tune the results as needed. It's time for an exciting Python adventure in BigQuery. Let's dive into a hands-on lab using the Gemini models to analyze customer reviews and gain valuable insights. We hope you enjoyed this course.

### [video_transcript] Video G4UPZOmM7hk
Source: https://www.youtube.com/watch?v=G4UPZOmM7hk
Time: 254.44-258.44s | https://www.youtube.com/watch?v=G4UPZOmM7hk&t=254s
ID: `7c456423128fa8b6` | Provenance: `whisper_hq`

Be sure to check out other Google Cloud courses for continued learning.

## 06. Analyze Customer Reviews with Gemini Using Python Notebooks (`lab`)
Sources: https://www.skills.google/paths/16/course_templates/1133/labs/648725

### [page] Progress
Source: https://www.skills.google/paths/16/course_templates/1133/labs/648725
ID: `21c4e40a0d844cd6` | Provenance: `extracted_page`

# Progress

Origen: https://www.skills.google/paths/16/course_templates/1133/labs/648725

### Use Case

access\_time
2 minutes

Start

[Certifications

0](/profile/badges?credential_sort=newest&credential_type=certification)
[Badges

2](/profile/badges?credential_type=skill_badge)

## Progress

---

2

## 07. Quiz (`quiz`)
Sources: https://www.skills.google/paths/16/course_templates/1133/quizzes/648726

### [page] Work with Gemini Models in BigQuery - Quiz | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/quizzes/648726
ID: `623c407af98f184e` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Quiz | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/quizzes/648726

### Quiz

Previous

Next

## 08. Reading (`document`)
Sources: https://www.skills.google/paths/16/course_templates/1133/documents/648727

### [page] Work with Gemini Models in BigQuery - Reading | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/documents/648727
ID: `45f84061d8740e3a` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Reading | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/documents/648727

Download document

Previous

Next

### [recovered_document] document: 648727
Source: https://www.skills.google/paths/16/course_templates/1133/documents/648727
ID: `d9ba5790a4c297ef` | Provenance: `recovered_local_resource`

## Page 1

Course

reading

list

T-GEMINIBQ-I

|

Work

with

Gemini

models

in

BigQuery

v.1.5

●

Introduction

to

AI

and

machine

learning

in

BigQuery

●

Model

creation

overview

●

CREATE

MODEL

syntax

●

ML.GENERATE_TEXT

function

●

End-to-end

user

journey

for

each

model

●

Agent

Platform

access

control

with

IAM

●

Google

Models

●

Vector

Search

and

Embeddings

course

on

Google

Skills

and

Coursera

●

Introduction

to

Agent

Platform

Studio

course

on

Google

Skills

and

Coursera

