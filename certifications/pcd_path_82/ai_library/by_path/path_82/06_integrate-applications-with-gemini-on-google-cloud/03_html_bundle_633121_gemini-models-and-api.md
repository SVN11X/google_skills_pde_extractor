# Gemini models and API

- Module: Integrate Applications with Gemini on Google Cloud (`course_templates_980`)
- Submodule: `html_bundle_633121` (kind: `html_bundle`, order: 3)
- Chunks: 9 | Kinds: page, recovered_html_bundle, rise_deep_observation
- Sources: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121

## [page] Gemini Enterprise Agent Platform and the Gemini models - Gemini models and API | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `6cce7c93a3064b1d` | Provenance: `extracted_page`

# Gemini Enterprise Agent Platform and the Gemini models - Gemini models and API | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121

#html-bundle-iframe

Previous

Next

## [recovered_html_bundle] html_bundle: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `08f38cd2686eeb98` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `1d5e2decee9aa1b4` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `b6cd969930860b05` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `3e5c8d0de3f5b4b4` | Provenance: `recovered_local_resource`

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

## [recovered_html_bundle] html_bundle: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `103e94a1c00fdbb0` | Provenance: `recovered_local_resource`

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

## [rise_deep_observation] Observación: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `6da074675287ebb6` | Provenance: `visible_rise_state_not_full_coverage`

# Gemini models and API

Lección de origen: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
Identificador Rise: `MELuddNPIpYN0Myu4QVwQ_lk7wo2uBj6`
Evidencia: texto y estados visibles; no constituye verificación de todas las interacciones.

## Bloque `clskoctc500l93b74b9amgksq`

Gemini is a family of generative AI models from Google that is designed for multimodal use cases.

## Bloque `cmokc4qx9000e07n3ema561m8`

Click each tab to learn more about some of the currently featured series of models.

## Bloque `cmokc4qx9000f07n3bjfa6tpq`

GEMINI 3.1 PRO
GEMINI 3 FLASH
GEMINI 3 PRO IMAGE

Designed for comprehensive multimodal understanding and complex problem solving.

Features a 1M token context window.

Can process vast datasets that include text, audio, images, video, PDFs, and code repositories.

## Bloque `clskog3mc007m13d345fw093e`

Google has other model families, such as Veo, which generates videos from text prompts. It also has embeddings models that generate vector representations from text and images. View the documentation for a complete list of Google models
(opens in a new tab)
.

## Bloque `clskofc7t00my3b74smns0srp`

Gemini API in Gemini Enterprise Agent Platform

Use the Gemini API to interact with Gemini models from your application with the Google Gen AI SDK for your choice of programming language.

## Bloque `cmokji5e9000x07gj8j8j7hct`

Model endpoint

__________________________

Models in Agent Platform are exposed through a publisher or tuned model endpoint that's specific to your Google Cloud project.

To generate content with multimodal inputs and streaming support, the streamGenerateContent
(opens in a new tab)
 endpoint is invoked.

## Bloque `cmokjdo0901ub3b7kmpqhl1vx`

Benefits of using the Gemini API

## [rise_deep_observation] Observación: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `5c5e5ec735b94957` | Provenance: `visible_rise_state_not_full_coverage`

The Gemini API in Agent Platform is quite powerful, so let's explore some of the benefits of using the API.

To learn more, click each item to expand it.

## Bloque `clskog3kl000l14engoohej35`

Access to powerful gen AI models
Flexibility
Scalability
Ease of use

## Bloque `clskonb9u001014enb0qx9d4p`

Sample use cases of the Gemini API

__________________________

Generate code from natural language descriptions.

Generate and edit images conversationally with text and image prompts.

Answer questions about the content of images and videos.

Generate different creative text formats, like poems, code, scripts, musical pieces, email, letters, and stories.

## Bloque `cmokma9eu000y07cggli7heq9`

Use the Gemini API

## Bloque `cmokjp0ww002c06kv47wr4vik`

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

## [rise_deep_observation] Observación: 633121
Source: https://partner.skills.google/paths/82/course_templates/980/html_bundles/633121
ID: `431acf90d9a56d54` | Provenance: `visible_rise_state_not_full_coverage`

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

Imagen visible: `images/bb17ab5f6f044183.jpg`
Descripción:

Imagen visible: `images/e1d25e36c4db2d02.jpg`
Descripción:

Imagen visible: `images/23f4bb2856e1a7e3.jpg`
Descripción:

Imagen visible: `images/5d159d3286b4bc51.jpg`
Descripción:

Imagen visible: `images/c4ab70f269e6c561.jpg`
Descripción:

