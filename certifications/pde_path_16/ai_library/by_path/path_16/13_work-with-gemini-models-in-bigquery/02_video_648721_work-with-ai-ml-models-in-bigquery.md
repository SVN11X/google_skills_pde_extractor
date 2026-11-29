# Work with AI/ML Models in BigQuery

- Module: Work with Gemini Models in BigQuery (`course_templates_1133`)
- Submodule: `video_648721` (kind: `video`, order: 2)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1133/video/648721, https://www.youtube.com/watch?v=Z5LPDE8bodA

## [page] Work with Gemini Models in BigQuery - Work with AI/ML Models in BigQuery | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648721
ID: `5bd402688b8cace0` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Work with AI/ML Models in BigQuery | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648721

Previous

Mark as completed
Next

## [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 0.67-133.45s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=0s
ID: `5cf2aed42d17f0a7` | Provenance: `whisper_hq`

To get ready for creating an AI project, let's join Diane and Tate for an enlightening conceptual exploration. They first wonder what specific AI tasks can be solved with BigQuery. As mentioned in the previous lesson, BigQuery enables AI capabilities through a built-in feature called BigQuery ML. It allows you to create and run AI models by using either structured query language SQL queries, or Python code. It supports predictive AI tasks like sales forecasting and product classification, Gen AI tasks like feedback generation and marketing campaign automation, and a hybrid approach that combines both. Depending on the tasks, you can choose from various models. For prediction AI tasks, regression model for housing price prediction, classification model for spam or non-spam email, clustering models for customer segmentation, time series model like ARIMA Plus for sales or stock market forecasting, for generative AI tasks, Gemini for various content generation tasks, article summarization, text and image analysis, and translation. Note that Gemini is Google's most advanced GenAI model. It's a family of models that can handle multimodal data including text image audio video and code cloud AI services like natural language API for specific language understanding and translation API for machine translation that sounds exciting it appears the major issues encountered by Diane and Tate could be solved by combining forces with BigQuery ML and Gemini the next significant question is how the workflow to build AI and ML models in BigQuery can be split into two primary stages create and use model creation construct an AI ML model according to specific tasks model use serve the model to solve tasks to create a model you can use the sequel

## [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 133.45-259.03s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=133s
ID: `686d20752097cdae` | Provenance: `whisper_hq`

statement create model this stage comprises three iterative steps data Data preparation, perform feature preprocessing, including both structured data like those in tables and unstructured data like texts and images. Model creation, either train a BigQuery built-in ML model or refer to remote GenAI models. Model evaluation, assesses how the model performs by using the function ML.evaluate. When the evaluation falls below expectation, you can retrain or tune the model with new training data, thus restarting the iterative process. In terms of deployment, BigQuery ML supports three main types of models based on their hosting location. Local models reside within BigQuery and can be trained either internally in BigQuery or externally in Agent Platform. These built-in models mainly focus on predictive AI tasks. These include classification, like a logistic regression model, regression like a linear regression model, and time series forecasting, like an ARIMAplus model. You are recommended to start with simple options, such as logistic regression and linear regression, and use the results as a benchmark to compare against more complex models, such as deep neural networks , which take more time and computing resources to train and deploy. models, hosted an agent platform, and referenced by BigQuery. These include pre-trained GenAI models like Gemini and CloudAI services like natural language APIs. Imported models, trained anywhere and imported into BigQuery from cloud storage. For example, Open Neural Network Exchange, ONNX, TensorFlow, and XGBoost. Depending on the model type, the create model statement differs slightly local models specify the model type such as linear underscore reg in the options section

## [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 259.99-398.09s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=259s
ID: `02c6cca273a9f5bb` | Provenance: `whisper_hq`

remote models pre-trained gen ai foundation models set up the connection refer to the endpoint an endpoint is a way to interact with a deployed ml model it's essentially a url or api that allows you to send input data for example text images numerical features to the model and receive predictions or results in return remote models cloud ai apis similarly you need to establish a connection to agent platform specify the service type such as cloud ai vision imported models in addition to describing the model type like tensorflow you must provide the path where the the model is stored on Cloud Storage. You'll explore the coding examples to create a remote model using both SQL and Python in the following labs. Once the model is created, it's time to unleash its potential. The use stage unfolds in three iterative steps, model serving, model explanation, optional, and model monitoring. Get ready for the thrilling climax, model serving. Simply run a BigQuery ML function against different models, and you're all set. For predictive AI tasks, like prediction, classification, and clustering, use the ml.predict function. For time series forecasting, use ml.forecast. For generative AI tasks, like content generation, summarization, and rephrasing, use ml.generate__text. ml.understand__text is available for language analysis, and ml.translate handles machine translation. Next is model explanation, which aims to understand how each feature contributes to the predicted result. It's optional and only applicable to predictive AI models. You can use ml.explanation underscore predict for non-time series models, particularly supervised models such as regression models and DNN. while ml.explanation underscore forecast is for time series models. Finally is model monitoring.

## [video_transcript] Video Z5LPDE8bodA
Source: https://www.youtube.com/watch?v=Z5LPDE8bodA
Time: 398.09-485.28s | https://www.youtube.com/watch?v=Z5LPDE8bodA&t=398s
ID: `0f025e5833b7c29a` | Provenance: `whisper_hq`

Model monitoring in BigQuery ML focuses on data to monitor model performance. This involves comparing a model's serving data with its training data to prevent data skew and comparing new serving data with previously used serving data to prevent data drift. Commonly used functions for data monitoring include ml.describe__data, ml.validate__data__skew, and ml.validate__data__drift. Link the dots. Now you have a full workflow to create and use an AI model with BigQuery ML. Quiz time. Let's put your knowledge to the test before diving into the code. In terms of deployment, what are the major AI and ML model types in BigQuery, you can choose more than one. Local models, remote models, imported models, exported models. A, B, and C are correct. Did you get it? Take a moment to consider the difference between the models and how the SQL statement, create model, can be used to create them differently. All right, buckle up and get ready. Next, Diane and Tate will showcase their skills to build a customer relationship management application using BigQuery and Gemini.

