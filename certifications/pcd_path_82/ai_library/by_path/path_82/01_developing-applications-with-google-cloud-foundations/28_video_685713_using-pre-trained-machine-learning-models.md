# Using pre-trained machine learning models

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `video_685713` (kind: `video`, order: 28)
- Chunks: 3 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/874/video/685713, https://www.youtube.com/watch?v=VlWEBy6Krxs

## [page] Adding intelligence to your application - Using pre-trained machine learning models | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/874/video/685713
ID: `250157744df74f7d` | Provenance: `extracted_page`

# Adding intelligence to your application - Using pre-trained machine learning models | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/874/video/685713

Previous

Mark as completed
Next

## [video_transcript] Video VlWEBy6Krxs
Source: https://www.youtube.com/watch?v=VlWEBy6Krxs
Time: 0.0-131.16s | https://www.youtube.com/watch?v=VlWEBy6Krxs&t=0s
ID: `c2fdaaccec9613c8` | Provenance: `whisper_hq`

Pre-trained learning models can help you add powerful features to your applications. Google Cloud offers several pre-trained machine learning models that you can use to add intelligence to your application. Vision AI lets you perform complex image detection. Speech-to-text and text-to-speech enable developers to convert audio to text and text to audio. Translation AI lets you translate an arbitrary string into any supported language. The Cloud Translation API is highly responsive. Websites and applications can use the Cloud Translation API for fast, dynamic translation of text from a source language to a target language. Natural Language AI lets you extract information about entities that are mentioned in text documents, news articles, or blog posts. You can use the Cloud Natural Language API to understand sentiment about your product on social media, or parse intent from customer conversations. Video AI lets you search video files to extract and label entities at the shot, frame, or video level. The Video Intelligence API annotates videos stored in cloud storage and helps you identify key entities in your video and when they occur within the video. Document AI takes unstructured data from documents and transforms it into structured data, making it easier to understand, analyze, and consume. AutoML in Gemini Platform enables users with limited ML expertise to train high-quality models specific to their business needs. AutoML lets you train models on images, tabular data, or videos without writing any code. You can also use your own data to build and train your own custom ML models by using frameworks like TensorFlow and PyTorch. It's really easy to invoke the REST APIs to implement machine learning in your application. No ML knowledge is required.

## [video_transcript] Video VlWEBy6Krxs
Source: https://www.youtube.com/watch?v=VlWEBy6Krxs
Time: 131.16-233.94s | https://www.youtube.com/watch?v=VlWEBy6Krxs&t=131s
ID: `460885fa639e4e9b` | Provenance: `whisper_hq`

In this example, we are using the Vision API to process an image that's stored in cloud storage. We invoke the REST API and send it a JSON request, and we receive a JSON response with the attributes that describe the image. Let's take a look at a few examples now. The Vision API can categorize objects under labels and perform optical character recognition, or OCR. The Vision API can detect landmarks, logos, faces, and explicit content. For example, the Vision API can analyze faces and return information about emotions and headwear. In the wedding picture, the API accurately returns the emotional expressions on the faces in the picture. In the picture of the Sphinx, Vision API correctly detects that the image is from the Sphinx in Las Vegas and not the Sphinx in Egypt. The Speech-to-Text API enables developers to convert audio to text. It handles 110 languages and variants to support your global user base. You can transcribe the text of users dictating to an application's microphone, enable command and control through voice, transcribe audio files, and more. Here's an example of how Google uses machine learning. Google's conference room systems perform occupancy detection by using motion detection with a VC camera. Every 30 seconds, the system sends a PubSub notification indicating whether motion was detected or not. It also sends a PubSub notification when a call starts or ends. If motion is detected between 6 and 8 minutes after the meeting start time, the room counts as occupied. Otherwise, it's empty and is available for someone else to reserve.

