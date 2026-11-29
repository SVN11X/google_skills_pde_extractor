# Developing Applications on Google Cloud: Deploying and Maintaining Your Application

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `lab_685737` (kind: `lab`, order: 52)
- Chunks: 22 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/874/labs/685737

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `fb001cc48e570486` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/874/labs/685737

#### Checkpoints

Set up the Python application and necessary resources

Check my progress

/ 40

Containerize and publish the application to Artifact Registry

Check my progress

/ 10

Deploy the app to Cloud Run

Check my progress

/ 10

Find the issue and fix the application

Check my progress

/ 30

Add Error Reporting to the application

Check my progress

/ 10

Set up the Python application and necessary resources

Check my progress

/ 40

Containerize and publish the application to Artifact Registry

Check my progress

/ 10

Deploy the app to Cloud Run

Check my progress

/ 10

Find the issue and fix the application

Check my progress

/ 30

Add Error Reporting to the application

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview) provides a single location for storing and managing your packages and [Docker](https://www.docker.com/) container images.

[Cloud Build](https://cloud.google.com/build/docs/overview) is a service that executes your builds on Google Cloud.

[Cloud Run](https://cloud.google.com/run/docs/overview/what-is-cloud-run) is a managed compute platform that lets you run containers on Google's scalable infrastructure.

[Google Cloud Observability](https://cloud.google.com/products/operations) provides integrated monitoring, logging, and tracing managed services for applications.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `56203b94e993b795` | Provenance: `extracted_page`

[Cloud Client Libraries](https://cloud.google.com/apis/docs/client-libraries-explained) are the recommended method for calling Google Cloud APIs from your applications. Cloud Client Libraries use the natural conventions and style of the programming language that you're using for your application. Cloud Client Libraries handle low-level communication with the server, including authentication and retry logic.

Google APIs use the [OAuth 2.0](https://developers.google.com/identity/protocols/oauth2) protocol for authentication and authorization.

[Secret Manager](https://cloud.google.com/secret-manager/docs/overview) lets you store API keys, passwords, certificates, and other sensitive data as binary blobs or text strings.

In this lab, you run a [Python](https://www.python.org/) application in Cloud Shell, and then deploy the application to Cloud Run. You work through issues that arise when the application is moved to Cloud Run, and explore application development features of Google Cloud's operations suite.

### What you will learn

In this lab, you learn how to perform the following tasks:

- Containerize and publish a Python web application to Artifact Registry.
- Deploy a containerized application to Cloud Run.
- Use logs to debug application issues.
- Add Error Reporting to an application.

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `6dfe02d6b138fbc0` | Provenance: `extracted_page`

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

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

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `258370cc31140230` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

- You can list the active account name with this command:

gcloud auth list

**Output:**

Credentialed accounts:
- @.com (active)

**Example output:**

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `02664e4f1ac07e57` | Provenance: `extracted_page`

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- You can list the project ID with this command:

gcloud config list project

**Output:**

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Set up the Python application and necessary resources

In this task, you download the Python application and create the resources used by the current version of the app.

**Note:** For most languages, indentation is used to make code more readable. Python uses indentation to indicate a block of code, so indentation must be correct. The number of spaces used for indentation must be consistent. Mixing spaces and tabs for indentation can also cause issues. **This lab uses four spaces for Python indentation.**

### Create the Firestore database

1. To create the [Firestore](https://cloud.google.com/firestore/docs/) database, in Cloud Shell, run the following command:

gcloud firestore databases create --location={{{ project\_0.default\_region | region }}}

The Firestore database is used to store book and user profile data.
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the Cloud Storage bucket with the correct permissions

1. To create the [Cloud Storage](https://cloud.google.com/storage/docs/) bucket, run the following command:

gcloud storage buckets create gs://${GOOGLE\_CLOUD\_PROJECT}-covers --location={{{ project\_0.default\_region | region }}} --no-public-access-prevention --uniform-bucket-level-access

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `394a25a56d5f589d` | Provenance: `extracted_page`

The Cloud Storage bucket is used to store book cover images. The bucket has [uniform bucket level access](https://cloud.google.com/storage/docs/uniform-bucket-level-access) and does not use [public access prevention](https://cloud.google.com/storage/docs/public-access-prevention).

**Note:** If the command fails and the error indicates that the account does not have any valid credentials, try the command again. The permissions for the Google Skills student account might not have propagated yet.
2. To make all objects in the bucket publicly readable, run the following command:

gcloud storage buckets add-iam-policy-binding gs://${GOOGLE\_CLOUD\_PROJECT}-covers --member=allUsers --role=roles/storage.legacyObjectReader

### Create the OAuth consent screen

When you use OAuth 2.0 for authorization, your app requests one or more scopes of access from a Google Account. Google displays a consent screen to the user to capture the user's consent to share data with the application.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **APIs & Services > OAuth consent screen**.
2. Click **Get Started**.
3. For **App name**, enter **Bookshelf**.
4. For **User support email**, select the student email.
5. Click **Next**.
6. For **Audience**, select **Internal**, and then click **Next**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `fe2e9180799e1117` | Provenance: `extracted_page`

Users with access to the project will be able to log in to the app.
7. In the lab instructions panel, copy the **Username**.
8. For **Email addresses**, paste the copied username, and then click **Next**.
9. Enable the checkbox to agree to the user data policy, and then click **Continue**.
10. Click **Create**.
11. In the navigation menu, click **Branding**.
12. Click **+ Add Domain**.
13. In the **Authorized domains** section, for **Authorized domain 1**, enter **cloudshell.dev**.
14. Click **Save**.
15. In the navigation menu, click **Data Access**.
16. Click **Add or Remove Scopes**.
17. At the beginning of the list, select the box next to **openid**.
18. For **Filter**, enter **userinfo.profile**, press ENTER, and then select the box next to the `.../auth/userinfo.profile` scope.
19. For **Filter**, clear the `userinfo.profile` filter, enter **contacts**, press ENTER, and then select the box for the `.../auth/contacts` scope.
20. Click **Update**.

You should see two non-sensitive scopes (openid and userinfo.profile), and one sensitive scope (contacts).
21. Click **Save**.

### Create the OAuth 2.0 credentials

1. In the navigation menu, click **Clients**, and then click **+ Create Client**.
2. For **Application type**, select **Web application**.
3. For **Name**, enter **Bookshelf**.
4. For **Authorized redirect URIs**, click **+ Add URI**.

The URI specified here will be used when Google redirects the browser back to the application after capturing user consent.
5. To get the redirect URI, in Cloud Shell, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `c32d4d6f3200b9ec` | Provenance: `extracted_page`

echo "https://8080-${WEB\_HOST}/oauth2callback"
6. Copy the URI that was created by the echo command, and then, for **URIs 1**, paste in the URI.
7. Click **Create**.
8. Click **Download JSON**, and then save the client secret JSON to your local machine.

The client secret file will be used to verify your app with Google.
9. Click **OK**.
10. In Cloud Shell, click **More** () on the Cloud Shell toolbar, and then click **Upload**.
11. Click **Choose Files**, and select the client secret JSON file, and then click **Open**.
12. Click **Upload**.

The client secret JSON file is now available in the home directory. The contents of this file will be used during the OAuth process.

### Store client secret JSON in Secret Manager

Secret Manager is a secure and recommended place to store the client secret JSON file.

1. The Secret Manager API is pre-enabled in your lab environment. To verify it is enabled, in Cloud Shell, run the following command:

gcloud services list --enabled --filter="name:secretmanager.googleapis.com"
2. To rename the client secret file, run the following command:

mv ~/client\_secret\*.json ~/client\_secret.json
3. To create the secret, run the following command:

gcloud secrets create bookshelf-client-secrets --data-file=$HOME/client\_secret.json

There is now a secret named `bookshelf-client-secrets` that can be accessed from your application.
4. To create a secret for the Flask secret key, run the following command:

tr -dc A-Za-z0-9 </dev/urandom | head -c 20 | gcloud secrets create flask-secret-key --data-file=-

This command creates a random 20 character alphanumeric password, and then stores it in a secret named `flask-secret-key`.

### Copy the Python code to Cloud Shell

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `484d6366ee91cdaa` | Provenance: `extracted_page`

1. To copy the Python code from a Cloud Storage bucket into the home directory, run the following command:

gcloud storage cp gs://cloud-training/devapps-foundations/code/lab3/bookshelf.zip ~ && unzip ~/bookshelf.zip -d ~ && rm ~/bookshelf.zip
2. To check the contents of the bookshelf directory, run the following command:

cd ~
   ls -R bookshelf

You should see a list that contains seven Python files, a requirements file, and six template files:

bookshelf:
   booksdb.py main.py oauth.py profiledb.py requirements.txt secrets.py storage.py templates translate.py
   bookshelf/templates:
   base.html error.html form.html list.html profile.html view.html

### Install the required dependencies

1. To list the dependencies in the requirements file, run the following command:

cat ~/bookshelf/requirements.txt

The requirements file specifies the following dependencies:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `113c7abe9717bb10` | Provenance: `extracted_page`

- [Flask](https://pythonbasics.org/what-is-flask-python/): a web framework module used to design Python web applications
   - [Gunicorn](https://gunicorn.org/): a Python HTTP server that runs on Linux
   - [Cloud Logging](https://cloud.google.com/logging): used to log information from the application
   - [Firestore](https://cloud.google.com/firestore/docs/): a fast, fully managed, serverless, NoSQL document database built for ease of application development
   - [Cloud Storage](https://cloud.google.com/storage/docs/): Google Cloud's unified object storage
   - [Secret Manager](https://cloud.google.com/secret-manager/docs/overview): secure storage for sensitive data
   - [Google support for OAuth 2.0](https://developers.google.com/identity/protocols/oauth2): authentication and authorization for Google APIs
   - [Cloud Translation API](https://cloud.google.com/translate/docs/overview): API to detect language of text and translate text to other languages
2. To install the dependencies in the requirements file, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

[pip](https://pypi.org/project/pip/) is the package installer for Python. This `pip3` command installs the packages specified in the *requirements.txt* file for use with Python version 3.

### Test the application

1. To start the HTTP server, run the following command:

cd ~/bookshelf; EXTERNAL\_HOST\_URL="https://8080-${WEB\_HOST}" ~/.local/bin/gunicorn -b :8080 main:app

There is an environment variable being passed in to the application:

- `EXTERNAL_HOST_URL` specifies the scheme and hostname that should be used in the callback URL.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `59a33d06f2ad7746` | Provenance: `extracted_page`

The application is now hosted on port 8080.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. This page displays a list of all existing books. There are no books yet.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
3. Right-click this *Wizard of Oz* book cover image, and save it to your computer as `oz.png`:
4. Click **+ Add book**.

You must be logged-in to add a book, so you're asked to choose an account for signing in with Google:
5. Click the student email, and then click **Continue**.
6. Click **Allow**.
7. Enter the following information into the form:

| Field | Value |
   | --- | --- |
   | Title | Wonderful Wizard of Oz |
   | Author | Frank L. Baum |
   | Date Published | 1900 |
   | Description | There's no place like home! |
8. For **Cover Image**, click **Choose File**.
9. Select the file that you downloaded (oz.png), and click **Open**.
10. Click **Save**.

You're returned to the view page, and your book details are shown. The book details are stored in the Firestore database, and the cover image is stored in Cloud Storage.
11. Click the email address.

The profile is displayed. The language select control should show `English`.
12. Change the **Preferred Language** to **Spanish**, and then click **Save**.
13. Click the *Wonderful Wizard of Oz* book.

The view page now contains both the original English description and the Spanish translation.
14. In Cloud Shell, to quit the application, press CTRL+C.

To verify the objective, click **Check my progress**.
Set up the Python application and necessary resources.

## Task 2. Containerize and publish the application to Artifact Registry

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `0e5183c62c79e9e4` | Provenance: `extracted_page`

In this task, you use Cloud Build to containerize the application and publish it to Artifact Registry.

### Create the repository

1. To create the [Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview) repository, in Cloud Shell, run the following command:

gcloud artifacts repositories create app-repo \
   --repository-format=docker \
   --location={{{ project\_0.default\_region | region }}}

The repository will hold your application container.
2. To show the repository details, run the following command:

gcloud artifacts repositories describe app-repo \
   --location={{{ project\_0.default\_region | region }}}

### Build, containerize, and publish the application

You can create your own [Dockerfile](https://docs.docker.com/engine/reference/builder/) to package your application into a Docker image, but [Cloud Build](https://cloud.google.com/build/docs/overview) can use [buildpacks](https://cloud.google.com/docs/buildpacks/overview) to build the container for you.

1. To build the application using Cloud Build, run the following command:

gcloud builds submit \
   --pack image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
   ~/bookshelf

**Note:** If an error indicates that permission was denied, the required permissions for Cloud Build may not have propagated yet. Retry the command until the permissions propagate and the build completes. It may take a couple of minutes.

The command builds the Docker image of the code in the `~/bookshelf` directory and stores it in the *app-repo* repository in Artifact Registry.
2. To see the list of builds, run the following command:

gcloud builds list

The *bookshelf* build is listed.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `3284945ba1c6da1c` | Provenance: `extracted_page`

To verify the objective, click **Check my progress**.
Containerize and publish the application to Artifact Registry.

## Task 3. Deploy the app to Cloud Run and test the application

In this task, you deploy the application to Cloud Run and then test the application in Cloud Run.

### Deploy the app to Cloud Run

1. To deploy the application to [Cloud Run](https://cloud.google.com/run/docs/overview/what-is-cloud-run), run the following command:

gcloud run deploy bookshelf \
   --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
   --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
   --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT}

**Note:** The **EXTERNAL\_HOST\_URL** environment variable is no longer needed.
2. If you're asked to enable APIs, enter `y`.

The command deploys the image you just built to Cloud Run. You specify that unauthenticated calls are allowed because users only need to log in when they want to create, modify, or delete books. The `GOOGLE_CLOUD_PROJECT` environment variable is provided to the application because it is not available in Cloud Run by default.

Cloud Run deploys the application.

**Note:** If you get an error indicating that run.googleapis.com cannot be accessed, the API enablement may not have propagated to Cloud Run yet. Repeat the Cloud Run command until it works.
3. To get the application URL, run the following command:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"
4. Click the link created by the previous command.

A new tab should open and the message "Service Unavailable" (or another error) is shown.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `3bdb3457f8b295ff` | Provenance: `extracted_page`

The application is not running correctly: You must determine why.

To verify the objective, click **Check my progress**.
Deploy the app to Cloud Run.

## Task 4. Find the issue and fix the application

In this task, you use logs to help fix the issue.

### Find the issue by using the logs

When you encounter an issue with your application, logs in [Cloud Logging](https://cloud.google.com/logging) can often help you fix the issue.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **Cloud Run**.
2. Click **bookshelf**, and then click the **Logs** tab.

The logs are specific to the Bookshelf application on Cloud Run. If you look through the logs, you should see a `permission denied` error for `secretmanager.versions.access`.

When the app is running in Cloud Shell, the application is using the credentials of the logged-in user. Your student user can access items in [Secret Manager](https://cloud.google.com/secret-manager/docs/overview), write files to Cloud Storage, and call the Translation API.

Unless you supply a service account, Cloud Run applications use the [Compute Engine default service account](https://cloud.google.com/compute/docs/access/service-accounts#default_service_account). This default service account does not have those permissions.

It is a best practice to create a service account specific to your application, attach it to the application, and then provide the correct permissions to the service account.

### Configure the service account and redeploy

1. The `bookshelf-run-sa` service account has been pre-created for the application. To verify the service account in Cloud Shell, run the following command:

gcloud iam service-accounts describe bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `27e4a93a8a351324` | Provenance: `extracted_page`

You haven't added any permissions yet. To determine the correct role to add, you can look at the [IAM basic and predefined roles reference](https://cloud.google.com/iam/docs/understanding-roles). The [Secret Manager roles](https://cloud.google.com/iam/docs/understanding-roles#secret-manager-roles) include the *Secret Manager Secret Accessor* role, which should provide the minimal permissions for accessing secrets.

**Note:** You can use an iterative process to determine the permissions to add until the application runs correctly. For this lab, you will grant the required permissions to the service account without going through this process.
2. To add the required roles, run the following commands:

gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/secretmanager.secretAccessor" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudtranslate.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/datastore.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/storage.objectUser" \
   --condition=None

The permissions are for the Secret Manager, the Cloud Translation API, Firestore, and Cloud Storage.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `8657a0f3481e3a10` | Provenance: `extracted_page`

The running application will not immediately pick up the permissions, but it will within a few minutes. To avoid the delay, the app can be redeployed.
3. To redeploy the application with a service account, run the following command:

gcloud run deploy bookshelf \
   --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
   --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
   --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT} \
   --service-account=bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com
4. To open the application, run the following command, and then click the link:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"

You may see an error. This error occurs because the permissions for the service account may have not yet propagated.

If you look at the Bookshelf logs for the Cloud Run service, you can see errors, which may include **Missing or insufficient permissions**. The app will fail until the permissions are propagated and the service account can call the required Google Cloud services.
5. Until the app successfully opens, close the application tab, and click the generated URL again.

When the permissions have been propagated, the familiar **Books** page will be displayed.

### Test and fix OAuth

1. In the application, click **Login**.

The login fails.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `bc5d6dad95fce7b2` | Provenance: `extracted_page`

The error message indicates that access is blocked, the app sent an invalid request, and the error is a redirect URI mismatch. This error is occurring because the OAuth configuration is only set up for running in `cloudshell.dev`, not the Cloud Run service URL.
2. In the Google Cloud console, select the **Navigation menu** (), then select **APIs & Services > OAuth consent screen**, and then select **Branding**.
3. Click **+ Add Domain**.
4. In Cloud Shell, run the following command:

echo "bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"

The command builds the application's URL without the `https://`.
5. Copy the domain name into the clipboard, and then paste it in **Authorized domain 2**.
6. Click **Save**.
7. In the navigation menu, select **Clients**.
8. In **OAuth 2.0 Client IDs**, click **Bookshelf**.
9. For **Authorized redirect URIs**, click **+ Add URI**.
10. To get the redirect URI, in Cloud Shell, run the following command:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app/oauth2callback"
11. Copy the URI that was created by the echo command, and then, for **URIs 2**, paste in the URI.
12. Click **Save**.

The secret is only loaded once for the application, so you need to redeploy the application.
13. For your fix to take effect, redeploy the app with the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `1baa7ae56101dcdc` | Provenance: `extracted_page`

gcloud run deploy bookshelf \
    --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
    --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
    --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT} \
    --service-account=bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com
14. When the application is deployed, run the following command, and then click the generated URL:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"

The application is up and running.
15. In the application, click **Login**, and then log the user in by providing consent.

The email address is now a link.
16. Click the email address.

The preferred language is still Spanish.

To verify the objective, click **Check my progress**.
Fix the application.

## Task 5. Explore features of Google Cloud Observability

In this task, you explore some of the features of Google Cloud Observability that can be used to maintain the health of your application.

### Add Error Reporting to the application

[Error Reporting](https://cloud.google.com/error-reporting/docs/grouping-errors) aggregates errors in your running cloud services.

1. To add the required role to the service account, in Cloud Shell, run the following command:

gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/errorreporting.writer" \
   --condition=None
2. In Cloud Shell, in a file editor, open the `~/bookshelf/requirements.txt` file.
3. Add the following line:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `15815330eae02e78` | Provenance: `extracted_page`

google-cloud-error-reporting==1.12.0

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
   google-api-python-client==2.178.0
   google-auth==2.40.3
   google-auth-oauthlib==1.2.2
   google-cloud-translate==3.21.1
   google-cloud-error-reporting==1.12.0
4. Save the file.
5. To install the updated dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user
6. In a file editor, open the file `~/bookshelf/main.py`.
7. On the line after the `cloud_logging` import statement, add the following code:

from google.cloud import error\_reporting
8. After the `/profile` endpoint, add the following code:

@app.route('/raiseerror')
   def raise\_error():
   """
   Manually raise an error.
   """
   log\_request(request)
   print('raise\_error()')
   error\_client = error\_reporting.Client()
   error\_message = 'Intentionally Created Error'
   error\_client.report(
   message=error\_message,
   http\_context=error\_reporting.build\_flask\_context(request),
   )
   session['error\_message'] = f"{error\_message}"
   return redirect(url\_for('.error'))

Calling the `/raiseerror` endpoint will simulate an error by raising an error to Error Reporting and redirecting to the error page.
9. Save the file.
10. To build and redeploy the application, run the following commands:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `b7072e613bdbd4c2` | Provenance: `extracted_page`

gcloud builds submit \
    --pack image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
    ~/bookshelf
    gcloud run deploy bookshelf \
    --image={{{ project\_0.default\_region | region }}}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/app-repo/bookshelf \
    --region={{{ project\_0.default\_region | region }}} --allow-unauthenticated \
    --update-env-vars=GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT} \
    --service-account=bookshelf-run-sa@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com
11. When the application is deployed, run the following command, and then click the generated URL:

echo "https://bookshelf-$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)").{{{ project\_0.default\_region | region }}}.run.app"
12. Add `/raiseerror` to the end of the URL, and then press ENTER.

You're redirected to the application error page, with the error `Intentionally Created Error`.
13. Replace `error` with `raiseerror` in the URL, and then press ENTER.

You're redirected to the application error page again. You will look at these errors in a later step.

To verify the objective, click **Check my progress**.
Add Error Reporting to the application.

### Explore the Cloud Run service details page

The Cloud Run service details page contains built-in dashboards that will help you manage your service.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **Cloud Run**.
2. Click **bookshelf**.

The **Metrics** tab is shown.
3. Click **Last 1 day**, and then select **Last 1 hour**.

The Metrics tab shows a list of service invocations that have happened over the past hour, and graphs of metrics that are automatically collected.
4. Click the **Logs** tab.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `b75de8f7cef2bea5` | Provenance: `extracted_page`

All logs for the Cloud Run service can be explored on this tab.

### Explore Cloud Logging

1. On the Google Cloud console title bar, in the **Search** field, type **Logging**, click **Search**, and then click **Logging**.

All logs are accessible here.
2. From the **All resources** dropdown menu, select **Cloud Run Revision**, then click **Apply**.

All Cloud Run logs are shown here. You can filter by service name or revision name.
3. For **Severity**, click **Error**.

The errors raised in the application are shown here. If you had more applications, using more services, it would be difficult to distinguish the different sources of errors from this view.

### Explore Error Reporting

1. On the Google Cloud console title bar, in the **Search** field, type **Error Reporting**, click **Search**, and then click **Error Reporting**.

Errors are grouped on this page. Many of the errors were automatically created when the Python application in Cloud Run crashed. The manually raised error is also shown.
2. Click **1 hour**.
3. Click **Intentionally Created Error**.

Similar errors are grouped here. Grouping errors can help you debug issues.
4. On one of the samples, click **View Logs**.

This link takes you back to Cloud Logging to this log entry. You can pin a logged error and explore logs that happened around the same time.

**Note:** In a real application, you should try to log any errors and information that might help you track down issues you encounter.

## Congratulations!

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685737
ID: `a2743afbc886ec44` | Provenance: `extracted_page`

You successfully containerized and deployed an application to Cloud Run, and debugged issues that arose. You granted required roles to the service account and updated the OAuth configuration to support both local and Cloud Run deployment. You added Error Reporting to the application, and then explored the application development features of Google Cloud Observability.

### Next Steps/Learn More

- Learn more about [application development](https://cloud.google.com/learn/training/application-development) on Google Cloud.
- Explore the [Google for Developers YouTube channel](https://www.youtube.com/@GoogleDevelopers).

## End your lab

When you have completed your lab, click **End Lab**. Google Skills removes the resources you’ve used and cleans the account for you.

You will be given an opportunity to rate the lab experience. Select the applicable number of stars, type a comment, and then click **Submit**.

The number of stars indicates the following:

- 1 star = Very dissatisfied
- 2 stars = Dissatisfied
- 3 stars = Neutral
- 4 stars = Satisfied
- 5 stars = Very satisfied

You can close the dialog box if you don't want to provide feedback.

For feedback, suggestions, or corrections, please use the **Support** tab.

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

