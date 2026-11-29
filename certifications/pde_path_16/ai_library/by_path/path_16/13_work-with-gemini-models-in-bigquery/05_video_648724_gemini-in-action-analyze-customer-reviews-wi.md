# Gemini in Action: Analyze Customer Reviews with Python Notebooks

- Module: Work with Gemini Models in BigQuery (`course_templates_1133`)
- Submodule: `video_648724` (kind: `video`, order: 5)
- Chunks: 4 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1133/video/648724, https://www.youtube.com/watch?v=G4UPZOmM7hk

## [page] Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with Python Notebooks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648724
ID: `bf139330db7541b6` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with Python Notebooks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648724

Previous

Mark as completed
Next

## [video_transcript] Video G4UPZOmM7hk
Source: https://www.youtube.com/watch?v=G4UPZOmM7hk
Time: 0.0-133.58s | https://www.youtube.com/watch?v=G4UPZOmM7hk&t=0s
ID: `f17b26f561c595fd` | Provenance: `whisper_hq`

In the previous lesson, you learned how to use Gemini in BigQuery with SQL. In this lesson, Tate wants to demonstrate how to write Python to perform similar tasks. BigQuery integrates Colab Enterprise Notebooks, enabling developers to use Python directly within BigQuery without switching to a separate development environment. How do you decide between using SQL queries or Python notebooks besides personal preferences? Similarities Both methods can accomplish similar tasks in BigQuery. They both have the features offered by Google Cloud and BigQuery, such as code assistance with Gemini, autocomplete, and code management. Despite their similarities, each tool has its own unique advantages. Skillset SQL queries SQL-only users Python notebook Python users can also code in SQL with the imported BigQuery library. Flexibility Python offers greater flexibility with extensive libraries. Workflow automation Python has more control for end-to-end workflow automation. Performance SQL is highly optimized for large-scale data processing. Recommendation SQL for straightforward data analysis. Python for complex tasks and pipeline automation. Combine both in a Python notebook for data analysis and pipeline automation. Let's dive into the code. After installing the required packages, the first step is to import the Python libraries you use. From google.cloud, import BigQuery for querying data. from google.cloud import storage for uploading downloading and managing files in google cloud storage from vertexai.generative underscore models import generative model for interacting with gen ai models and import part for accessing a section of the input or output for a gen ai model import other libraries if needed like mathplotlib.pyplot as plt for data visualization

## [video_transcript] Video G4UPZOmM7hk
Source: https://www.youtube.com/watch?v=G4UPZOmM7hk
Time: 133.58-254.44s | https://www.youtube.com/watch?v=G4UPZOmM7hk&t=133s
ID: `397743e2efa6bcba` | Provenance: `whisper_hq`

You can use similar SQL code from the previous lab to build a dataset, create remote models, and analyze sentiment in the Python notebook. Tate wants to demonstrate a new task, audio analysis, by trying Gemini Flash, a new member of the Gemini family. First, create the model of Gemini Flash. Second, prompt to convert audio to scripts, summarize, decide sentiment, and generate a response. And yes, you can do all these in one prompt. Make sure to draft the prompt as specific, clear, and concise as possible. Finally, use the function mode.generateUnderscoreContent to get the results and save them in a JSON file. The result contains the transcript, summary, sentiment, and response as key value pairs in a JSON file. Recap time. In this course, you joined Diane, Tate, and Bea on their journey to solve a business challenge. They showed you how to manage customer relationships efficiently and at scale. They unlocked the secret workflow and chose Gemini Models and BigQuery on Google Cloud as their development tools. They followed a two-stage journey, model creation and model use, when they developed the AI application in BigQuery. To create a model, they use the SQL statement createModel. The specific syntax of this statement varies depending on the type of model being created, such as local, remote, or imported models. When it comes to using a generative AI model, they had several options, with ml.generate underscore text being the primary one. They specified the prompt and adjusted a few hyperparameters to tune the results as needed. It's time for an exciting Python adventure in BigQuery. Let's dive into a hands-on lab using the Gemini models to analyze customer reviews and gain valuable insights. We hope you enjoyed this course.

## [video_transcript] Video G4UPZOmM7hk
Source: https://www.youtube.com/watch?v=G4UPZOmM7hk
Time: 254.44-258.44s | https://www.youtube.com/watch?v=G4UPZOmM7hk&t=254s
ID: `7c456423128fa8b6` | Provenance: `whisper_hq`

Be sure to check out other Google Cloud courses for continued learning.

