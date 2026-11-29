## Gemini models and API

Gemini models and API

Gemini is a family of generative AI models from Google that is designed for multimodal use cases.

Click each tab to learn more about some of the currently featured series of models.

GEMINI 3.1 PRO
GEMINI 3 FLASH
GEMINI 3 PRO IMAGE

Designed for comprehensive multimodal understanding and complex problem solving.

Features a 1M token context window.

Can process vast datasets that include text, audio, images, video, PDFs, and code repositories.

Google has other model families, such as Veo, which generates videos from text prompts. It also has embeddings models that generate vector representations from text and images. View the documentation for a complete list of Google models
(opens in a new tab)
.

Gemini API in Gemini Enterprise Agent Platform

Use the Gemini API to interact with Gemini models from your application with the Google Gen AI SDK for your choice of programming language.

Model endpoint

__________________________

Models in Agent Platform are exposed through a publisher or tuned model endpoint that's specific to your Google Cloud project.

To generate content with multimodal inputs and streaming support, the streamGenerateContent
(opens in a new tab)
 endpoint is invoked.

Benefits of using the Gemini API

The Gemini API in Agent Platform is quite powerful, so let's explore some of the benefits of using the API.

To learn more, click each item to expand it.

Access to powerful gen AI models
Flexibility
Scalability
Ease of use

Sample use cases of the Gemini API

__________________________

Generate code from natural language descriptions.

Generate and edit images conversationally with text and image prompts.

Answer questions about the content of images and videos.

Generate different creative text formats, like poems, code, scripts, musical pieces, email, letters, and stories.

Use the Gemini API

1
2
3
4
1 of 6
Getting started

To get started using the Gemini API in Agent Platform, follow this process.

Click the Start or Next button (>) to learn more.

START
2 of 6
Step 1
Set up authentication

Authenticate to Gemini Enterprise Agent Platform using Application Default Credentials (ADC) or an API key.

Select a Google Cloud project with billing enabled.

Enable the Agent Platform API.

Install the Google Cloud CLI and initialize it by running: gcloud init

If not using Cloud Shell, create local authentication credentials by running: gcloud auth application-default login

To use Agent Platform, acquire the Agent Platform User (roles/aiplatform.user) IAM role on your project.

3 of 6
Step 2
Get a Google Cloud API key

For testing purposes, you can use an API key instead of ADC to authenticate to Agent Platform.

Select a Google Cloud project with billing enabled.

Enable the Agent Platform API.

Edit the organization policy that disables service account API key creation to not enforced.

Create a service account, and grant it the Gemini Enterprise Agent Platform Express User role.

Create the API key, and select the previously created service account through which API calls will be authenticated.

4 of 6
Step 3
Install the SDK

Agent Platform provides SDKs for use with applications written in Python, Go, Node.js, and Java. A REST API is also available.

For example, install and update the Gen AI SDK for Python by running: pip install --upgrade google-genai

Refer to the documentation
(opens in a new tab)
 for other programming languages.

5 of 6
Step 4
Develop your app

Use your preferred supported programming language to develop your app.

Initialize a client object using the genai library.

Invoke the appropriate model endpoint with relevant prompts.

Process the model response.

For more details, refer to the sample code
(opens in a new tab)
 documentation.

6 of 6
Summary

The Gemini API enables you to generate content, understand images, and generate and run code. Using the different model endpoints and tools, you can develop AI agents and applications with various AI capabilities.

Explore these guides
(opens in a new tab)
 to learn how to develop advanced features for your applications on Agent Platform.

START AGAIN

---

## Estado visible 1

Fuente: https://storage.googleapis.com/cloud-training/cls-html5-courses/T-GEMPRO-B/2.0/content/index.html

SKIP TO LESSON
Gemini models and API

Gemini is a family of generative AI models from Google that is designed for multimodal use cases.

Click each tab to learn more about some of the currently featured series of models.

GEMINI 3.1 PRO
GEMINI 3 FLASH
GEMINI 3 PRO IMAGE

Designed for comprehensive multimodal understanding and complex problem solving.

Features a 1M token context window.

Can process vast datasets that include text, audio, images, video, PDFs, and code repositories.

Google has other model families, such as Veo, which generates videos from text prompts. It also has embeddings models that generate vector representations from text and images. View the documentation for a complete list of Google models
(opens in a new tab)
.

Gemini API in Gemini Enterprise Agent Platform

Use the Gemini API to interact with Gemini models from your application with the Google Gen AI SDK for your choice of programming language.

Model endpoint

__________________________

Models in Agent Platform are exposed through a publisher or tuned model endpoint that's specific to your Google Cloud project.

To generate content with multimodal inputs and streaming support, the streamGenerateContent
(opens in a new tab)
 endpoint is invoked.

Benefits of using the Gemini API

The Gemini API in Agent Platform is quite powerful, so let's explore some of the benefits of using the API.

To learn more, click each item to expand it.

Access to powerful gen AI models
Flexibility
Scalability
Ease of use

Sample use cases of the Gemini API

__________________________

Generate code from natural language descriptions.

Generate and edit images conversationally with text and image prompts.

Answer questions about the content of images and videos.

Generate different creative text formats, like poems, code, scripts, musical pieces, email, letters, and stories.

Use the Gemini API

1
2
3
4
1 of 6
Getting started

To get started using the Gemini API in Agent Platform, follow this process.

Click the Start or Next button (>) to learn more.

START
2 of 6
Step 1
Set up authentication

Authenticate to Gemini Enterprise Agent Platform using Application Default Credentials (ADC) or an API key.

Select a Google Cloud project with billing enabled.

Enable the Agent Platform API.

Install the Google Cloud CLI and initialize it by running: gcloud init

If not using Cloud Shell, create local authentication credentials by running: gcloud auth application-default login

To use Agent Platform, acquire the Agent Platform User (roles/aiplatform.user) IAM role on your project.

3 of 6
Step 2
Get a Google Cloud API key

For testing purposes, you can use an API key instead of ADC to authenticate to Agent Platform.

Select a Google Cloud project with billing enabled.

Enable the Agent Platform API.

Edit the organization policy that disables service account API key creation to not enforced.

Create a service account, and grant it the Gemini Enterprise Agent Platform Express User role.

Create the API key, and select the previously created service account through which API calls will be authenticated.

4 of 6
Step 3
Install the SDK

Agent Platform provides SDKs for use with applications written in Python, Go, Node.js, and Java. A REST API is also available.

For example, install and update the Gen AI SDK for Python by running: pip install --upgrade google-genai

Refer to the documentation
(opens in a new tab)
 for other programming languages.

5 of 6
Step 4
Develop your app

Use your preferred supported programming language to develop your app.

Initialize a client object using the genai library.

Invoke the appropriate model endpoint with relevant prompts.

Process the model response.

For more details, refer to the sample code
(opens in a new tab)
 documentation.

6 of 6
Summary

The Gemini API enables you to generate content, understand images, and generate and run code. Using the different model endpoints and tools, you can develop AI agents and applications with various AI capabilities.

Explore these guides
(opens in a new tab)
 to learn how to develop advanced features for your applications on Agent Platform.

START AGAIN