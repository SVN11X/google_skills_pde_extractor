# Gemini in Action: Analyze Customer Reviews with SQL

- Module: Work with Gemini Models in BigQuery (`course_templates_1133`)
- Submodule: `video_648722` (kind: `video`, order: 3)
- Chunks: 6 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1133/video/648722, https://www.youtube.com/watch?v=PNsLYHr85Mw

## [page] Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with SQL | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1133/video/648722
ID: `5b25918ae76d3690` | Provenance: `extracted_page`

# Work with Gemini Models in BigQuery - Gemini in Action: Analyze Customer Reviews with SQL | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1133/video/648722

Previous

Mark as completed
Next

## [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 0.0-127.58s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=0s
ID: `44fcd71aefc3ecbc` | Provenance: `whisper_hq`

In the previous lesson, you explored the workflow for building an AI project in BigQuery, along with the key technologies and concepts involved in the process. Now Diane, the data analyst, is excited to show you how to analyze customer reviews with Gemini using PeerSQL in BigQuery. Get ready for some SQL magic! Let's first take a quick tour of your workspace, BigQuery Studio. This nifty graphic user interface GUI will be your playground for discovering, exploring, analyzing, and predicting data in BigQuery like a pro. On the left you'll find the menu acting as your command center. In the middle meet the explorer, your project folder, and organizational guru for queries, notebooks, external connections, models, and tables. It's like a filing cabinet but way cooler and on the right behold your real workspace the place where the magic happens start a sql query whip up a python notebook or unleash your creativity with data canvas the possibilities are endless remember diane tate and b the fantastic trio who are about to conquer the challenge of customer relationship management for coffee on wheels their quest began with data ingestion model creation data analysis and finally actions ready to conquer the coffee world from a technical perspective the workflow can be broken down into a five-step pipeline establish a connection to the generative ai remote models hosted on agent platform construct a data set from multimodal data using an object table that stores unstructured data such as text and images create a remote model to reference the endpoint of the Gemini model analyze customer reviews by extracting keywords determining sentiment and producing a report take action by formulating responses to customer feedback and planning marketing campaigns let's dive into each of

## [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 127.58-259.96s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=127s
ID: `c59c39551bf31125` | Provenance: `whisper_hq`

these steps in greater detail in the previous lesson you learned that you can create three main types of AI models in BigQuery. Local, remote, and imported. The type of model you create depends on where the model is hosted. Which category do Gemini models fall into? Yes, Gemini models, like other large foundation models, are remote models trained and deployed in Agent Platform, Google's AI development platform. To use them in BigQuery, you must first establish the connection. This can be done either through the UI or code. Create the connection. In the Google Cloud console, click Add. Choose Connections to External Data Sources. Select Agent Platform Remote Models. No coding is required. Grant Permission. Specify permissions to grant access. Choose the agent platform user to allow access to all resources in agent platform for more information on roles refer to agent platform access control with iam in the reading list ready to build the multimodal data set if you have unstructured data like text and image most likely your data is saved on cloud storage use the sql statement load data from files you need to specify the file name each column the data format which in this case is the the CSV file that includes customer feedback in text, and the file location on Cloud Storage. You then upload the image data using an object table. Object tables provide a structured way to access and analyze unstructured data stored in Cloud Storage. Think of them as a magical bridge that connects BigQuery with your messy data, such as images, songs, and movies. It's like giving BigQuery superpowers to handle all kinds of unstructured multimodal data, not just structured data like the numbers in tables. What does an object table do? It stores the references to data objects in cloud storage.

## [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 259.96-383.18s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=259s
ID: `8b475831c4323098` | Provenance: `whisper_hq`

Each row represents an object, and columns contain metadata such as uniform resource identifier, URI, content type, and size. One more thing to note, object tables use access delegation so users can access the object table without directly accessing Cloud Storage, which adds an additional layer of security. Let's examine the coding. Use the SQL statement CREATE EXTERNAL TABLE with the connection you created in the previous step. Set the following options. Object metadata. Specify how BigQuery should handle metadata associated with the unstructured data objects you're accessing. URIs. Specify the Cloud Storage Paths, URIs, where your unstructured data files are located. What happens next to the unstructured data in an object table? Well, through a technology called embeddings, that data is converted to numeric vectors that represent semantic meanings. Combined with structured data, these vectors form the input for AI and ML models, enabling further tasks such as prediction or generation. want to dive deeper into embeddings check out our vector search and embeddings course in the reading list once the data is prepared you proceed to create the Gemini models currently the widely used Gemini models include Gemini Pro and Gemini flash you get a chance to try both in the labs as you have learned from the previous lesson in addition to a regular create model statement you must specify the remote connection and the endpoint that refers to the Gemini model you want to use. Diane also needs to create a Gemini vision model to process image data. Once the model is created, use it to analyze customer reviews. The ml.generate underscore text function enables you to perform generative natural language tasks using data from BigQuery standard tables or object tables.

## [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 383.18-502.02s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=383s
ID: `f08983e68a95c127` | Provenance: `whisper_hq`

This function works by sending requests to a remote BigQuery ML model like Gemini and then returning the model's response. You need to specify the model you want to use and the object table for unstructured data, if any. Use struct to define the parameters for the generation tasks. For example, prompt the instruction to the model. Customize the model's response by adjusting parameters such as topP and temperature. Top P controls the range of words considered for output, while temperature influences the randomness within that range. For more information about parameter tuning, refer to the Introduction to Agent Studio course in the reading list. Let's explore the coding examples. ml.generate underscore text. This is where the magic happens. Specify the model you want to use, which is the Gemini model you created earlier. create a prompt to tell the model to extract the keywords and set the parameters follow the same syntax for the sentiment analysis only with a different prompt this time you tell the gemini model to classify a review as either positive or negative you can also prompt to analyze the images for example providing a caption and generating keywords note that here you refer to the gemini pro vision model and draft a prompt to explain the instructions as specifically as possible after thoroughly analyzing customer reviews the next step involves taking appropriate actions using the gemini model you can create responses to customer reviews automatically to personalize the response according to your preferences you can train the model by providing it with some examples this process is known as prompt tuning three primary methods are available zero shot prompting give instructions to the model without any examples

## [video_transcript] Video PNsLYHr85Mw
Source: https://www.youtube.com/watch?v=PNsLYHr85Mw
Time: 502.02-580.21s | https://www.youtube.com/watch?v=PNsLYHr85Mw&t=502s
ID: `5589adf0abe03a55` | Provenance: `whisper_hq`

for example you could simply prompt gemini ai to generate a response to the customer review one shot prompting provide a single example of the task you can illustrate to gemini if a customer says that the coffee tastes fresh the response can be thank you for choosing us we're delighted you enjoyed our service. Few-shot prompting provide numerous examples. For instance, you can guide Gemini's responses to different customer reviews including both positive and negative comments. You'll practice prompt tuning in the lab. Last but not least, prompts can be utilized to strategize marketing campaigns. Quiz time! Unleash your knowledge. In BigQuery, Which function can be used to perform language tasks by leveraging remote GenAI models? ml.generate underscore text ml.create underscore model ml.generate underscore prompt ml.create underscore table Did you get it right? Time for some hands-on practice! Join a lab session to analyze customer reviews and uncover valuable insights with Gemini in Bigquery using SQL. Get ready for a journey of discovery.

