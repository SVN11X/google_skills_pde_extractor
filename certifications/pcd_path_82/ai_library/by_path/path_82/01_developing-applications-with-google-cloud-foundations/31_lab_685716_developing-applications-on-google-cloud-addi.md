# Developing Applications on Google Cloud: Adding User Authentication and Intelligence to Your Application

- Module: Developing Applications with Google Cloud: Foundations (`course_templates_874`)
- Submodule: `lab_685716` (kind: `lab`, order: 31)
- Chunks: 34 | Kinds: page
- Sources: https://partner.skills.google/paths/82/course_templates/874/labs/685716

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `b12f525b27baee6d` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_templates/874/labs/685716

#### Checkpoints

Set up the Python application and necessary resources

Check my progress

/ 15

Create a Book

Check my progress

/ 20

Create OAuth authorization credentials for your application

Check my progress

/ 25

Add login, callback, and logout endpoints

Check my progress

/ 20

Test the Application

Check my progress

/ 20

Set up the Python application and necessary resources

Check my progress

/ 15

Create a Book

Check my progress

/ 20

Create OAuth authorization credentials for your application

Check my progress

/ 25

Add login, callback, and logout endpoints

Check my progress

/ 20

Test the Application

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Cloud Client Libraries](https://cloud.google.com/apis/docs/client-libraries-explained) are the recommended method for calling Google Cloud APIs from your applications. Cloud Client Libraries use the natural conventions and style of the programming language that you're using for your application. Cloud Client Libraries handle low-level communication with the server, including authentication and retry logic.

[Firestore](https://cloud.google.com/firestore/docs/) is a fast, fully managed, serverless, NoSQL document database built for automatic scaling, high performance, and ease of application development.

Google APIs use the [OAuth 2.0](https://developers.google.com/identity/protocols/oauth2) protocol for authentication and authorization.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `dbf14358810bba92` | Provenance: `extracted_page`

[Secret Manager](https://cloud.google.com/secret-manager/docs/overview) lets you store API keys, passwords, certificates, and other sensitive data as binary blobs or text strings.

The [Cloud Translation API](https://cloud.google.com/translate/docs/overview) enables your websites and applications to dynamically translate text programmatically. Cloud Translation can translate text for more than 100 languages, and it can detect the language of source text.

In this lab, you update a [Python](https://www.python.org/) application that manages a list of books. You add the ability to log in to the application by using OAuth, and require the user to log in when adding, editing, or deleting books.

You also use the Cloud Translation API to translate the book descriptions into a different language. You add a user profile that stores the preferred language for the user.

### What you will learn

In this lab, you learn to:

- Create a simple Python [Flask](https://flask.palletsprojects.com/) web application.
- Use Secret Manager to store sensitive application data.
- Use OAuth 2.0 to add user login to an application.
- Use the Cloud Translation API to detect the language of text and translate text.

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `dc6d4f471ad99992` | Provenance: `extracted_page`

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

You can also find the Username in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the Password in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `06e92e8c28d26491` | Provenance: `extracted_page`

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

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `60d48768b435fc6e` | Provenance: `extracted_page`

In this task, you download the Python application and create the resources used by the current version of the app.

**Note:** For most languages, indentation is used to make code more readable. Python uses indentation to indicate a block of code, so indentation must be correct. The number of spaces used for indentation must be consistent. Mixing space and tabs for indentation can also cause issues. **This lab uses four spaces for Python indentation.**

### Create the Firestore database

1. To create the [Firestore](https://cloud.google.com/firestore/docs/) database, in Cloud Shell, run the following command:

gcloud firestore databases create --location={{{ project\_0.default\_region | region }}}

The Firestore database is used to store book and user profile data.
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the Cloud Storage bucket with the correct permissions

1. To create the [Cloud Storage](https://cloud.google.com/storage/docs/) bucket, run the following command:

gcloud storage buckets create gs://{{{ project\_0.project\_id | project\_id}}}-covers --location={{{ project\_0.default\_region | region }}} --no-public-access-prevention --uniform-bucket-level-access

The Cloud Storage bucket is used to store book cover images. The bucket has [uniform bucket level access](https://cloud.google.com/storage/docs/uniform-bucket-level-access) and does not use [public access prevention](https://cloud.google.com/storage/docs/public-access-prevention).

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `56ff89708b96df58` | Provenance: `extracted_page`

**Note:** If the command fails and the error indicates that the account does not have any valid credentials, try the command again. The permissions for the Google Skills student account might not have propagated yet.
2. To make all objects in the bucket publicly readable, run the following command:

gcloud storage buckets add-iam-policy-binding gs://{{{ project\_0.project\_id | project\_id}}}-covers --member=allUsers --role=roles/storage.legacyObjectReader

To verify the objective, click **Check my progress**.
Set up the Python application and necessary resources

### Copy the Python code to Cloud Shell

1. To copy the Python code from a Cloud Storage bucket into the home directory, run the following command:

gcloud storage cp gs://cloud-training/devapps-foundations/code/lab2/bookshelf.zip ~ && unzip ~/bookshelf.zip -d ~ && rm ~/bookshelf.zip
2. To check the contents of the bookshelf directory, run the following command:

cd ~
   ls -R bookshelf

You should see a list that contains three Python files, a requirements file, and four template files:

bookshelf:
   booksdb.py main.py requirements.txt storage.py templates
   bookshelf/templates:
   base.html form.html list.html view.html

### Install the required dependencies

1. To list the dependencies in the requirements file, run the following command:

cat ~/bookshelf/requirements.txt

The requirements file specifies the following dependencies:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `b7dfa6a417111eb7` | Provenance: `extracted_page`

- [Flask](https://pythonbasics.org/what-is-flask-python/): a web framework module used to design Python web applications
   - [Gunicorn](https://gunicorn.org/): a Python HTTP server that runs on Linux
   - [Cloud Logging](https://cloud.google.com/logging): used to log information from the application
   - [Firestore](https://cloud.google.com/firestore/docs/): a fast, fully managed, serverless, NoSQL document database built for ease of application development
   - [Cloud Storage](https://cloud.google.com/storage/docs/): Google Cloud's unified object storage
2. To install the dependencies in the requirements file, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

[pip](https://pypi.org/project/pip/) is the package installer for Python. This `pip3` command installs the packages specified in the *requirements.txt* file for use with Python version 3.

### Test the application

1. To start the application, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully created the files, the application should now be hosted on port 8080.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. This page displays a list of all existing books. There are no books yet.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
3. Right-click this *Wizard of Oz* book cover image, and save it to your computer as `oz.png`:
4. In the application tab, click **+Add book**.
5. Enter the following information into the form:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `bfa63d628e3ff637` | Provenance: `extracted_page`

| Field | Value |
   | --- | --- |
   | Title | Wonderful Wizard of Oz |
   | Author | Frank L. Baum |
   | Date Published | 1900 |
   | Description | A young girl and her dog are carried away to a magical land, where they meet a bunch of unusual people and learn not to stand under houses. |
6. For **Cover Image**, click **Choose File**.
7. Select the file that you downloaded (oz.png), and click **Open**.
8. Click **Save**.

You're returned to the view page, and your book details are shown.
9. At the top of the page, click **Books**.

You're returned to the list page, and *Wonderful Wizard of Oz* is shown in the list, along with its book cover. The book details are stored in the Firestore database, and the cover image is stored in Cloud Storage.

**Note:** You can add other books, but do not modify Oz. It will be used for the rest of this lab.
10. In Cloud Shell, to quit the application, enter `CTRL-C`.

To verify the objective, click **Check my progress**.
Test the application and create a book

## Task 2. Create OAuth authorization credentials for your application

In this task, you create authorization credentials that identify your application to Google's OAuth 2.0 server.

### Create the OAuth consent screen

When you use OAuth 2.0 for authorization, your app requests one or more scopes of access from a Google Account. Google displays a consent screen to the user to capture the user's consent to share data with the application.

1. In the Google Cloud console, select the **Navigation menu** (), and then select **APIs & Services > OAuth consent screen**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5597c1f70c92a565` | Provenance: `extracted_page`

This page lets you select the type of users that will use your application. Internal users are users within your organization. External users are any users with a Google Account.
2. Click **Get Started**.
3. For **App name**, enter `Bookshelf`.
4. For **User support email**, select the student email.
5. Click **Next**.
6. For **Audience**, select **External**, and then click **Next**.

Users with a test account will be able to log in to the app.
7. On the left panel of the lab instructions, copy the *Username*.
8. For **Email addresses**, paste the copied username, and then click **Next**.
9. Enable the checkbox to agree to the user data policy, and then click **Continue**.
10. Click **Create**.
11. In the navigation menu, click **Branding**.
12. Click **+ Add Domain**.
13. In the **Authorized domains** section, for **Authorized domain 1**, enter `cloudshell.dev`.

When the application is running in Cloud Shell, `cloudshell.dev` is the domain name.
14. Click **Save**.
15. In the navigation menu, click **Data Access**.

Next, you need to select scopes that will be requested of users for your application. Scopes express the types of private user data in the user's Google Account that the application would like to access.

There are three types of scopes:

- *Sensitive scopes* require verification by Google before they can be presented to the user in a consent screen.
    - *Restricted scopes* include even more sensitive information, from apps like Gmail and Drive, and can require a more extensive review.
    - *Non-sensitive scopes* are scopes that are less sensitive, and they do not require verification by Google.
16. Click **Add or Remove Scopes**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `af53740d6a7d63c0` | Provenance: `extracted_page`

A list of scopes is presented.
17. At the beginning of the list, select the box next to **openid**.
18. For **Filter**, enter `userinfo.profile`, press Enter, and then select the box next to the `.../auth/userinfo.profile` scope.
19. For **Filter**, clear the userinfo.profile filter, enter `contacts`, press Enter, and then select the box for the `.../auth/contacts` scope.
20. Click **Update**.

You should see two non-sensitive scopes (openid and userinfo.profile), and one sensitive scope (contacts).

**Note:**  This lab will not use the contacts scope, but it's just used as an example. Your applications should use the minimum scopes required for the application.
21. Click **Save**.
22. In the navigation menu, click **Audience**.

Test users are required when users are external and publishing status is set to **Testing**.
23. Click **+ Add Users**.
24. On the left panel of the lab instructions, copy the **Username** again.
25. In the **Add users** pane, paste the copied username into the box, and then click **Save**.

### Create the OAuth 2.0 credentials

1. In the navigation menu, click **Clients**, and then click **+ Create Client**.
2. For **Application type**, select **Web application**.
3. For **Name**, enter `Bookshelf`.
4. For **Authorized redirect URIs**, click **+ Add URI**.

The URI specified here will be used when Google redirects the browser back to the application after capturing user consent.
5. To get the redirect URI, in Cloud Shell, run the following command:

echo "https://8080-${WEB\_HOST}/oauth2callback"
6. Copy the URI that was created by the echo command, and then, for **URIs 1**, paste in the URI.
7. Click **Create**.
8. Click **Download JSON**, and then save the client secret JSON to your local machine.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `d603b7f97fdd030a` | Provenance: `extracted_page`

The client secret file will be used to verify your app with Google.
9. Click **Ok**.
10. In Cloud Shell, click **More** () in the top-right toolbar, and then click **Upload**.
11. Click **Choose Files**, and select the client secret JSON file, and then click **Open**.
12. Click **Upload**.

The client secret JSON file is now available in the home directory. The contents of this file will be used during the OAuth process.
13. In Cloud Shell, run the following command:

cat ~/client\_secret\_\*.json

The JSON contents include the *client\_secret*, which should be treated like a password. For example, you never want to store this JSON file into a code repository.

### Store client secret JSON in Secret Manager

Secret Manager is a secure and recommended place to store the client secret JSON file.

1. To enable the Secret Manager API, run the following command:

gcloud services enable secretmanager.googleapis.com
2. To rename the client secret file, run the following command:

mv ~/client\_secret\*.json ~/client\_secret.json
3. To create the secret, run the following command:

gcloud secrets create bookshelf-client-secrets --data-file=$HOME/client\_secret.json

There is now a secret named `bookshelf-client-secrets` that can be accessed from your application.

Another secret value that is needed for your application is the Flask secret key, which is used to sign information in cookies.
4. To create a secret for the Flask secret key, run the following command:

tr -dc A-Za-z0-9 </dev/urandom | head -c 20 | gcloud secrets create flask-secret-key --data-file=-

This command creates a random 20 character alphanumeric password, and then stores it in a secret named `flask-secret-key`.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `970501d44e3c1da9` | Provenance: `extracted_page`

To verify the objective, click **Check my progress**.
Create OAuth authorization credentials for your application

## Task 3. Use Secret Manager for retrieving secrets in the application

In this task, you modify the application to use Secret Manager.

### Modify the requirements file to add Secret Manager

1. Open the file called `requirements.txt` with **nano** using the following command:

nano ~/bookshelf/requirements.txt
2. In the requirements file, use the down arrow to move to the first empty line, and then add the following line:

google-cloud-secret-manager==2.24.0

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
3. To save the file and exit, click CTRL-X, click `Y`, and then click Enter.
4. To install the updated versions of the dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Create a function to retrieve secrets

The `secrets.py` file contains code to retrieve secrets from Secret Manager.

1. To create the `secrets.py` file, run the following command:

cat > ~/bookshelf/secrets.py <<EOF
   import os
   from google.cloud import secretmanager
   def get\_secret(secret\_id, version\_id='latest'):
   # create the secret manager client
   client = secretmanager.SecretManagerServiceClient()
   # build the resource name of the secret version
   project\_id = os.getenv('GOOGLE\_CLOUD\_PROJECT')
   name = f"projects/{project\_id}/secrets/{secret\_id}/versions/{version\_id}"
   # access the secret version
   response = client.access\_secret\_version(name=name)
   # return the decoded secret
   return response.payload.data.decode('UTF-8')
   EOF

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `922be45c0c613957` | Provenance: `extracted_page`

The `get_secret()` function accepts a secret ID and an optional version ID. The requested secret is returned from the function.

### Modify main.py to use Secret Manager

The main code file should call Secret Manager to retrieve secrets.

1. In a file editor, open the file `~/bookshelf/main.py`.
2. After the import for `storage`, add the following line:

import secrets

This line imports the *secrets.py* file you just created.
3. In the *app.config.update* function call, change the *SECRET\_KEY* from:

SECRET\_KEY='secret', # don't store SECRET\_KEY in code in a production app

to:

SECRET\_KEY=secrets.get\_secret('flask-secret-key'),

The Flask secret key is no longer stored in the application code.
4. Save the file.

## Task 4. Create functions for OAuth flow

In this task, you add functions that manage the OAuth login flow.

When a user logs in to the web application, the app will start the [OAuth authorization sequence](https://developers.google.com/identity/protocols/oauth2#webserver). OAuth allows the user to authenticate and consent to access being requested by the application. The OAuth authorization sequence looks like this:

The authorization sequence begins when the application redirects the browser to a Google URL. Google handles the user authentication, session selection, and user consent. The result is an authorization code, which the application can exchange for an access token and a refresh token.

The application stores the refresh token for future use, and uses the access token to access Google APIs. The Bookshelf application calls a Google API to retrieve information about the user. When the access token expires, the application uses the refresh token to obtain a new access token.

### Add dependencies

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `8f02a46a5175c080` | Provenance: `extracted_page`

The Python OAuth client for Google requires three more Python packages.

1. In the `~/bookshelf/requirements.txt` file, add the following lines:

google-api-python-client==2.178.0
   google-auth==2.47.0
   google-auth-oauthlib==1.2.2

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
   google-api-python-client==2.178.0
   google-auth==2.47.0
   google-auth-oauthlib==1.2.2
2. Save the file.
3. To install the updated versions of the dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Add OAuth functions to manage the authorization flow

The `oauth.py` file contains code to retrieve an OAuth token from Google.

1. To create the `oauth.py` file, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `261b030c2c58f408` | Provenance: `extracted_page`

cat > ~/bookshelf/oauth.py <<EOF
   import google.oauth2.credentials
   import google\_auth\_oauthlib.flow
   from uuid import uuid4
   from googleapiclient.discovery import build
   from werkzeug.exceptions import Unauthorized
   def \_credentials\_to\_dict(credentials):
   """
   Convert credentials mapping (object) into a dictionary.
   """
   return {
   'token': credentials.token,
   'refresh\_token': credentials.refresh\_token,
   'token\_uri': credentials.token\_uri,
   'client\_id': credentials.client\_id,
   'client\_secret': credentials.client\_secret,
   'scopes': credentials.scopes,
   'id\_token': credentials.id\_token,
   }
   def authorize(callback\_uri, client\_config, scopes):
   """
   Builds the URL that will be used for redirection to Google
   to start the OAuth flow.
   """
   # specify the flow configuration details
   flow = google\_auth\_oauthlib.flow.Flow.from\_client\_config(
   client\_config=client\_config,
   scopes=scopes,
   )
   flow.redirect\_uri = callback\_uri
   # create a random state
   state = str(uuid4())
   # get the authorization URL
   authorization\_url, state = flow.authorization\_url(
   # offline access allows access token refresh without reprompting the user
   # using online here to force log in
   access\_type='online',
   state=state,
   prompt='consent',
   include\_granted\_scopes='false',
   )
   return authorization\_url, state
   def handle\_callback(callback\_uri, client\_config, scopes, request\_url, stored\_state, received\_state):
   """
   Fetches credentials using the authorization code in the request URL,
   and retrieves user information for the logged-in user.
   """
   # validate received state
   if received\_state != stored\_state:
   raise Unauthorized(f'Invalid state parameter:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `4062bb2d99eb14be` | Provenance: `extracted_page`

received={received\_state} stored={stored\_state}')
   # specify the flow configuration details
   flow = google\_auth\_oauthlib.flow.Flow.from\_client\_config(
   client\_config=client\_config,
   scopes=scopes
   )
   flow.redirect\_uri = callback\_uri
   # get a token using the details in the request
   flow.fetch\_token(authorization\_response=request\_url)
   credentials = flow.credentials
   oauth2\_client = build('oauth2','v2',credentials=credentials, cache\_discovery=False)
   user\_info = oauth2\_client.userinfo().get().execute()
   return \_credentials\_to\_dict(credentials), user\_info
   EOF

The `authorize()` function starts the authorization sequence. It configures the flow by using the passed in *client\_config* parameter, which will be built from the OAuth configuration JSON string stored as a secret. The *callback\_uri* specifies where Google will call with the authorization code. This URI must match a URI configured as an authorized redirect URI for the Bookshelf application. The `flow.authorization_url()` call builds the full URL for the redirection to Google. A state is created and passed in, and it will be stored in the session to match this call with the eventual callback. The authorization URL and state are returned to the caller.

The `handle_callback()` function is used when the callback is received from Google. The state specified in the callback URL must match the stored state that was sent in the authorization URL. The `flow.fetch_token()` call can then be used to fetch the credentials, including the refresh and access tokens. The returned credentials are then used to call Google and receive user info for the logged-in user. The credentials and user info are then returned to the caller.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `a4ffc9baa24c63a8` | Provenance: `extracted_page`

**Note:** The *oauth2\_client.userinfo()* line might show an error message in your IDE indicating that there is no userinfo member. A Resource object is returned by *build()*, and the valid members are not known at compile time. This error can be ignored.

## Task 5. Add login, callback, and logout endpoints

In this task, you use the OAuth functions you just created to implement login, logout, and callback endpoints.

### Modify the HTML templates

1. To create an *error template*, run the following command:

cat > ~/bookshelf/templates/error.html <<EOF
   {% extends "base.html" %}
   {% block content %}
   <h3>Error: {{error\_message}}</h3>
   {% endblock %}
   EOF

When logging in, the user might encounter an error. This page will be used to display the error.
2. In a file editor, open the file `~/bookshelf/templates/base.html`.

Login and logout links will be added to the application.
3. In the *navbar* section, on the line after the *closing tag (/ul)* of the *unordered list (ul)* with `class="nav navbar-nav"`, add the following section:

<ul class="nav navbar-nav navbar-right">
   {% if session['credentials'] %}
   <div class="navbar-brand">{{session['user'].email}}</div>
   <div class="navbar-brand"><a href="/logout">Logout</a></div>
   {% else %}
   <div class="navbar-brand"><a href="/login">Login</a></div>
   {% endif %}
   </ul>

The file will now look like this:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5bdc6a6cb8b660b3` | Provenance: `extracted_page`

<!DOCTYPE html>
   <html lang="en">
   <head>
   <title>Bookshelf</title>
   <meta charset="utf-8">
   <meta name="viewport" content="width=device-width, initial-scale=1">
   <link rel="stylesheet" href="//maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
   </head>
   <body>
   <div class="navbar navbar-default">
   <div class="container">
   <div class="navbar-header">
   <div class="navbar-brand">Bookshelf</div>
   </div>
   <ul class="navbar-nav">
   <li><a href="/">Books</a></li>
   </ul>
   <ul class="nav navbar-nav navbar-right">
   {% if session['credentials'] %}
   <div class="navbar-brand">{{session['user'].email}}</div>
   <div class="navbar-brand"><a href="/logout">Logout</a></div>
   {% else %}
   <div class="navbar-brand"><a href="/login">Login</a></div>
   {% endif %}
   </ul>
   </div>
   </div>
   <div class="container">
   {% block content %}{% endblock %}
   </div>
   </body>
   </html>

The base template now uses the session to check if the user is logged in. If the user is logged in, the user's email address and a logout link are shown. If the user is not logged in, a login link is shown.
4. Save the file.

### Modify imports

1. In a file editor, open the file `~/bookshelf/main.py`.
2. Add `session` to the *flask* imports.

The flask imports should now look like this:

from flask import current\_app, Flask, redirect, render\_template
   from flask import request, url\_for, session

A *session* will provide access to information that is associated with the logged-in user. The session data will be stored in cookies.
3. After the `cloud_logging import` line, add the following lines:

import json
   import os
   from urllib.parse import urlparse

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `d7e62ae17ffa5651` | Provenance: `extracted_page`

In `main.py`, the `json` library is used to convert the client secret string to a mapping (object), and the `os` library is used to use environment variables. The `urlparse()` function will be used to replace the scheme and hostname in a URL.
4. After the import for `secrets`, add the following line:

import oauth

This imports the OAuth functions you created.

### Add configuration items

1. In the `app.config.update()` function call, add the following lines after the `ALLOWED_EXTENSIONS` line:

CLIENT\_SECRETS=json.loads(secrets.get\_secret('bookshelf-client-secrets')),
   SCOPES=[
   'openid',
   'https://www.googleapis.com/auth/contacts.readonly',
   'https://www.googleapis.com/auth/userinfo.email',
   'https://www.googleapis.com/auth/userinfo.profile',
   ],
   EXTERNAL\_HOST\_URL=os.getenv('EXTERNAL\_HOST\_URL'),

The following configuration items are added:

- `CLIENT_SECRETS` contains a mapping (object) for the OAuth configuration that was stored in Secret Manager.
   - `SCOPES` contains a list of scopes to be requested.
   - `EXTERNAL_HOST_URL` is used to determine the callback URL. When you use *Web Preview* with Cloud Shell, the application set to run as localhost (127.0.0.1) port 80 is exposed to the internet on `https://8080-...-cloudshell.dev`. This URL will be used to convert the localhost URL for the callback endpoint to the publicly accessible URL. The value will be passed in as an environment variable.

### Add endpoints and supporting functions

1. After the `log_request()` function (which starts with `def log_request():`), add the following functions:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5e96dc4b0159035d` | Provenance: `extracted_page`

def logout\_session():
   """
   Clears known session items.
   """
   session.pop('credentials', None)
   session.pop('user', None)
   session.pop('state', None)
   session.pop('error\_message', None)
   session.pop('login\_return', None)
   return
   def external\_url(url):
   """
   Cloud Shell routes https://8080-\*\*\*/ to localhost over http
   This function replaces the localhost host with the configured scheme + hostname
   """
   external\_host\_url = current\_app.config['EXTERNAL\_HOST\_URL']
   if external\_host\_url is None:
   # force https
   if url.startswith('http://'):
   url = f"https://{url[7:]}"
   return url
   # replace the scheme and hostname with the external host URL
   parsed\_url = urlparse(url)
   replace\_string = f"{parsed\_url.scheme}://{parsed\_url.netloc}"
   new\_url = f"{external\_host\_url}{url[len(replace\_string):]}"
   return new\_url
   @app.route('/error')
   def error():
   """
   Display an error.
   """
   log\_request(request)
   if "error\_message" not in session:
   return redirect(url\_for('.list'))
   # render error
   return render\_template('error.html', error\_message=session.pop('error\_message', None))
   @app.route("/login")
   def login():
   """
   Login if not already logged in.
   """
   log\_request(request)
   if not "credentials" in session:
   # need to log in
   current\_app.logger.info('logging in')
   # get authorization URL
   authorization\_url, state = oauth.authorize(
   callback\_uri=external\_url(url\_for('oauth2callback', \_external=True)),
   client\_config=current\_app.config['CLIENT\_SECRETS'],
   scopes=current\_app.config['SCOPES'])
   current\_app.logger.info(f"authorization\_url={authorization\_url}")
   # save state for verification on callback
   session['state'] = state
   return

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `aee7a0eea982352c` | Provenance: `extracted_page`

redirect(authorization\_url)
   # already logged in
   return redirect(session.pop('login\_return', url\_for('.list')))
   @app.route("/oauth2callback")
   def oauth2callback():
   """
   Callback destination during OAuth process.
   """
   log\_request(request)
   # check for error, probably access denied by user
   error = request.args.get('error', None)
   if error:
   session['error\_message'] = f"{error}"
   return redirect(url\_for('.error'))
   # handle the OAuth2 callback
   credentials, user\_info = oauth.handle\_callback(
   callback\_uri=external\_url(url\_for('oauth2callback', \_external=True)),
   client\_config=current\_app.config['CLIENT\_SECRETS'],
   scopes=current\_app.config['SCOPES'],
   request\_url=external\_url(request.url),
   stored\_state=session.pop('state', None),
   received\_state=request.args.get('state', ''))
   session['credentials'] = credentials
   session['user'] = user\_info
   current\_app.logger.info(f"user\_info={user\_info}")
   return redirect(session.pop('login\_return', url\_for('.list')))
   @app.route("/logout")
   def logout():
   """
   Log out and return to root page.
   """
   log\_request(request)
   logout\_session()
   return redirect(url\_for('.list'))

The `logout_session()` function clears known session entries.

The `external_url()` function replaces the scheme and hostname of a URL with a different hostname for external access. If the replacement hostname is not specified, the function will ensure that the returned URL is using https.

The `/error` endpoint is used to display an error.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `5082c2d5901d7e03` | Provenance: `extracted_page`

The `/login` endpoint checks the session to see if a user is logged in. A user is logged in if credentials are stored in the session. If the user is not logged in, `oauth.authorize()` is called to get the authorization URL and state for the redirection to Google. The state is saved in the session, and then the browser is redirected to the authorization URL.

The `/oauth2callback` endpoint is called by Google during the authorization process. If there was an error, then the process was unsuccessful, and the user is redirected to the error page. If not an error, `handle_callback()` is called to retrieve the token and user information. At the end of the process, the user is redirected to the previous page where the login was automatically started, or to the root page (book list) if there is no return location.

The `/logout` endpoint logs out the user by removing credentials and user data from the session, and returns to the root page.

### Force log in when adding, editing, or deleting books

A user can browse the books on the bookshelf without being logged in. However, it makes sense to force a user to log in before they can modify the books in any way.

When a user tries to add, edit, or delete a book, but they are not logged in, they should be forced to login.

1. In the `add()` function, directly after the call to `log_request()`, add the following lines:

# must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.add')
   return redirect(url\_for('.login'))

In `add()`, if the user is not logged in, they are returned to the add page after login.
2. In the `edit()` function, directly after the call to `log_request()`, add the following lines:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `91448881e87d09a4` | Provenance: `extracted_page`

# must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.edit', book\_id=book\_id)
   return redirect(url\_for('.login'))

In `edit()`, if the user is not logged in, they are returned to the edit page for this book after login.
3. In the `delete()` function, directly after the call to `log_request()`, add the following lines:

# must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.view', book\_id=book\_id)
   return redirect(url\_for('.login'))

In `delete()`, if the user is not logged in, they are returned to the view page for this book after login.
4. Save the file.

### Test the application

1. To start the HTTP server, in Cloud Shell, run the following command:

cd ~/bookshelf; EXTERNAL\_HOST\_URL="https://8080-$WEB\_HOST" ~/.local/bin/gunicorn -b :8080 main:app

There is an environment variable being passed in to the application:

- `EXTERNAL_HOST_URL` specifies the scheme and hostname that should be used in the callback URL. If this environment variable is not specified, the redirect\_uri passed to Google in the authorization URL will use the hostname that the application sees in incoming URLs: `127.0.0.1:8080`, which is localhost. [Web Preview](https://cloud.google.com/shell/docs/using-web-preview) forwards requests from the cloudshell.dev URL to localhost (http://127.0.0.1:8080).
   **Note:** If asked to authorize Cloud Shell, click **Authorize**.
2. To open the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. You should see the *Wizard of Oz* book. The user is not logged in.
3. Click **+ Add book**.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `2b725f0c1c35a718` | Provenance: `extracted_page`

You must be logged in to add a book, so you're asked to choose an account for signing in with Google:
4. Click the student email, and then click **Continue**.

Google will now obtain consent for any restricted or non-sensitive scopes that are being requested. In this case, downloading all of your contacts is a sensitive scope.
5. Click **Allow**.

You're returned to the application on the *Add book* page. You're logged in, with your email in the upper right corner. If you look at the logs in Cloud Shell, you should see the callback call from Google:

INFO:main:REQ: GET http://127.0.0.1:8080/oauth2callback?state=88789b07-2474-423f-b572-f5d4a3240ace&code=4g0AfJohXm0vtB2eYHnRaAeM8m-VCmnssg5YgrjoJstTLmHaVq8nlbJo5uzIS67NbWTXTOqDw&scope=email%20profile%20openid%20https://www.googleapis.com/auth/contacts.readonly%20https://www.googleapis.com/auth/userinfo.email%20https://www.googleapis.com/auth/userinfo.profile&authuser=0&hd=qwiklabs.net&prompt=consent

The user consented to access, so the parameter named `code` has the authorization code that was subsequently exchanged for the credentials. The scopes allowed are also returned.
6. Click **Books**, and then click **+ Add Book**.

You're already logged in, so you can go directly to the *Add book* page.
7. Click **Logout**, and then click **Login**.
8. Click the student email, then click **Continue**, and then click **Cancel**.

You're returned to the error page. Look at the logs in Cloud Shell. You should see the callback made by Google, which should look something like this:

INFO:main:REQ: GET http://127.0.0.1:8080/oauth2callback?error=access\_denied&state=72342071-c8dc-43be-8184-9f6bd6069cd5

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `c646e6ef6e1eeab9` | Provenance: `extracted_page`

In this case, the consent was not provided, so the authorization code was not returned and the application cannot get credentials for the user.
9. In Cloud Shell, to quit the application, enter `CTRL-C`.

To verify the objective, click **Check my progress**.
Add login, callback, and logout endpoints

## Task 6. Create functions for translation

In this task, you create functions that use the Cloud Translation API to detect text language and translate text.

Calls to the [Cloud Translation API](https://cloud.google.com/translate/docs/overview) use the credentials of the application.

### Add Cloud Translation dependency

The application requires another Python package.

1. In the `~/bookshelf/requirements.txt` file, add the following line:

google-cloud-translate==3.21.1

The requirements.txt file should now look like this:

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
   google-cloud-secret-manager==2.24.0
   google-api-python-client==2.178.0
   google-auth==2.47.0
   google-auth-oauthlib==1.2.2
   google-cloud-translate==3.21.1
2. Save the file.
3. To install the updated dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Add translation functions

The `translate.py` file contains code to perform translation.

1. To create the `translate.py` file, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `0d2f12d32b87cd9f` | Provenance: `extracted_page`

cat > ~/bookshelf/translate.py <<EOF
   import os
   from google.cloud import translate
   PROJECT\_ID = os.getenv('GOOGLE\_CLOUD\_PROJECT')
   PARENT = f"projects/{PROJECT\_ID}"
   supported\_languages = None
   def get\_languages():
   """
   Gets the list of supported languages.
   """
   # use the global variable
   global supported\_languages
   # retrieve supported languages if not previously retrieved
   if not supported\_languages:
   client = translate.TranslationServiceClient()
   response = client.get\_supported\_languages(
   parent=PARENT,
   display\_language\_code='en',
   )
   supported\_languages = response.languages
   return supported\_languages
   def detect\_language(text):
   """
   Detect the language of the supplied text.
   Returns the most likely language.
   """
   client = translate.TranslationServiceClient()
   response = client.detect\_language(
   parent=PARENT,
   content=text,
   )
   return response.languages[0]
   def translate\_text(text, target\_language\_code):
   """
   Translate the text to the target language.
   """
   client = translate.TranslationServiceClient()
   response = client.translate\_text(
   parent=PARENT,
   contents=[text],
   target\_language\_code=target\_language\_code,
   )
   return response.translations[0]
   EOF

The `get_languages()` function retrieves the list of languages supported by the Cloud Translation API. Each language in the list contains an ID (language\_code) and the display text (display\_name).

The `detect_language()` function detects the language for a text string.

The `translate_language()` function translates text into a specified language.

## Task 7. Create a user profile for language selection and translate descriptions

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `cb35bee91353a972` | Provenance: `extracted_page`

In this task, you create a user profile for logged-in users. A preferred language can be selected for the user.

The profile will be stored in a [Firestore collection](https://firebase.google.com/docs/firestore/data-model#collections) named `profiles`. A default profile with a preferred language of English will be used until the user updates the profile.

### Add functions to read and update profiles

The `profiledb.py` file contains code to read and update user profiles. The email address of the user will be used as the profile key. In this implementation, the only item in the profile will be the preferred language.

1. To create the `profiledb.py` file, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `f9aa667f8e592a16` | Provenance: `extracted_page`

cat > ~/bookshelf/profiledb.py <<EOF
   from google.cloud import firestore
   default\_profile = { "preferredLanguage": "en" }
   def \_\_document\_to\_dict(doc):
   if not doc.exists:
   return None
   doc\_dict = doc.to\_dict()
   doc\_dict['id'] = doc.id
   return doc\_dict
   def read(email):
   """
   Return a profile by email.
   """
   db = firestore.Client()
   # retrieve a profile from the database by ID
   profile\_ref = db.collection("profiles").document(email)
   profile\_dict = \_\_document\_to\_dict(profile\_ref.get())
   # return empty dictionary if no profile
   if profile\_dict is None:
   profile\_dict = default\_profile.copy()
   return profile\_dict
   def read\_entry(email, key, default\_value=''):
   """
   Return a profile entry by email and key.
   """
   profile\_dict = read(email)
   return profile\_dict.get(key, default\_value)
   def update(data, email):
   """
   Update a profile, and return the updated profile's details.
   """
   db = firestore.Client()
   # update profile in database
   profile\_ref = db.collection("profiles").document(email)
   profile\_ref.set(data)
   return \_\_document\_to\_dict(profile\_ref.get())
   EOF

The `read()` function retrieves a profile for a specified user. If a profile is not found, a copy of the default profile is returned.

The `read_entry()` function returns a single value from a user's profile. If the key is not found in the user's profile, the passed in default value is returned instead.

The `update()` function creates or overwrites the user's profile with the specified data.

### Add the profile endpoint to view and edit a user profile

1. To create a new template for the user profile in `profile.html`, run the following command:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `deffc3b641bb99e5` | Provenance: `extracted_page`

cat > ~/bookshelf/templates/profile.html <<EOF
   {# [START form] #}
   {% extends "base.html" %}
   {% block content %}
   <h3>Profile for {{session['user']['email']}}</h3>
   <form method="POST" enctype="multipart/form-data">
   <div class="form-group">
   <label for="preferredLanguage">Preferred Language</label>
   <select id="preferredLanguage" name="preferredLanguage">
   {% for l in languages %}
   {% if l.language\_code == profile['preferredLanguage'] %}
   <option value="{{l.language\_code}}" selected>{{l.display\_name}}</option>
   {% else %}
   <option value="{{l.language\_code}}">{{l.display\_name}}</option>
   {% endif %}
   {% endfor %}
   </select>
   </div>
   <button type="submit" class="btn btn-success">Save</button>
   </form>
   {% endblock %}
   {# [END form] #}
   EOF

This template creates a single form with a select control and a submit button. The select control is loaded with all of the languages passed in using the `languages` list variable. The value of each entry is the `language_code`, and the `display_name` is shown in the select control. The initially displayed language is the `preferredLanguage` specified in the profile.
2. In a file editor, open the file `~/bookshelf/main.py`.
3. After the import for `oauth`, add the following lines:

import translate
   import profiledb

This imports the *translate.py* and *profiledb.py* files you just created.
4. To add the `/profile` endpoint, add the following function after the `/books/<book_id>/delete` endpoint:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `b3518d3f37869563` | Provenance: `extracted_page`

@app.route('/profile', methods=['GET', 'POST'])
   def profile():
   """
   If GET, show the form to collect updated details for the user profile.
   If POST, update the profile based on the specified form.
   """
   log\_request(request)
   # must be logged in
   if "credentials" not in session:
   session['login\_return'] = url\_for('.profile')
   return redirect(url\_for('.login'))
   # read existing profile
   email = session['user']['email']
   profile = profiledb.read(email)
   # Save details if form was posted
   if request.method == 'POST':
   # get book details from form
   data = request.form.to\_dict(flat=True)
   # update profile
   profiledb.update(data, email)
   session['preferred\_language'] = data['preferredLanguage']
   # return to root
   return redirect(url\_for('.list'))
   # render form to update book
   return render\_template('profile.html', action='Edit',
   profile=profile, languages=translate.get\_languages())

The profile can only be accessed for logged-in users, so the user is redirected to login if not already logged in.

The email of the logged-in user is taken from the user information in the session, and then the current profile is read.

The profile is rendered by using the *profile.html* template.

After you click the submit button, the profile is updated in the database, the preferred language for the user is stored in the session, and the browser is redirected to the root page.
5. Save the file.

### Navigate to the profile when clicking on the user's email address

1. In a file editor, open the file `~/bookshelf/templates/base.html`.
2. In this file, change the following line from:

<div class="navbar-brand">{{session['user'].email}}</div>

to:

<div class="navbar-brand"><a href="/profile">{{session['user'].email}}</a></div>

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `df2ed44b83dd52b6` | Provenance: `extracted_page`

This changes the displayed email address to a clickable link that redirects to the `/profile` endpoint.
3. Save the file.

### Translate the description on the view page

1. In a file editor, open the file `~/bookshelf/templates/view.html`.
2. In this file, change the following line from:

<p class="book-description">{{book.description}}</p>

to:

{% if translation\_language is not none %}
   <p class="book-description"><strong>Description ({{description\_language}}): </strong>{{book.description}}</p>
   <p class="book-description"><strong>Translation ({{translation\_language}}): </strong>{{translated\_text}}</p>
   {% else %}
   <p class="book-description"><strong>Description: </strong>{{book.description}}</p>
   {% endif %}

If translation\_language is not specified, the description is unchanged. However, if there is a translation language, then the language of the original description is displayed, and the next line shows the translated version with the text. The view endpoint must pass in this extra information.
3. Save the file.
4. In a file editor, open the file `~/bookshelf/main.py`.
5. After the `log_request()` function (which starts with `def log_request():`), add the following code:

# build a mapping of language codes to display names
   display\_languages = {}
   for l in translate.get\_languages():
   display\_languages[l.language\_code] = l.display\_name

The *detect\_language()* function returns a detected language code, but no display name. This code creates a mapping from language code to display name. This will be used for displaying the detected language on the view template.
6. Replace the *entire view endpoint* code with the following:

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `25aa242a7c048c73` | Provenance: `extracted_page`

@app.route('/books/<book\_id>')
   def view(book\_id):
   """
   View the details of a specified book.
   """
   log\_request(request)
   # retrieve a specific book
   book = booksdb.read(book\_id)
   current\_app.logger.info(f"book={book}")
   # defaults if logged out
   description\_language = None
   translation\_language = None
   translated\_text = ''
   if book['description'] and "credentials" in session:
   preferred\_language = session.get('preferred\_language', 'en')
   # translate description
   translation = translate.translate\_text(
   text=book['description'],
   target\_language\_code=preferred\_language,
   )
   description\_language = display\_languages[translation.detected\_language\_code]
   translation\_language = display\_languages[preferred\_language]
   translated\_text = translation.translated\_text
   # render book details
   return render\_template('view.html', book=book,
   translated\_text=translated\_text,
   description\_language=description\_language,
   translation\_language=translation\_language,
   )

The code now translates the book's description into the user's preferred language and passes the translation and languages to the template.
7. Save the file.

## Task 8. Test the application

1. To start the HTTP server, run the following command:

cd ~/bookshelf; EXTERNAL\_HOST\_URL="https://8080-$WEB\_HOST" ~/.local/bin/gunicorn -b :8080 main:app
2. To open the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. You should see the *Wizard of Oz* book.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
3. If the user is not logged in, click **Login**, and then log the user in by providing consent.

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `3e80a3d9200874ac` | Provenance: `extracted_page`

The email address should now be a link.
4. Click the email address.

The profile is displayed. The language select control should show `English`.
5. Change the **Preferred Language** to **Swahili**, and then click **Save**.
6. Click the *Wonderful Wizard of Oz* book.

The view page now contains both the original English description and the Swahili translation.

To verify the objective, click **Check my progress**.
Test the application

## Congratulations!

You successfully modified an application to use OAuth to log in users. You then added a user profile with a preferred language, and you used the Cloud Translation API to provide translations for book descriptions.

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

**Lab Last Tested November 9, 2026**

## [page] Overview
Source: https://partner.skills.google/paths/82/course_templates/874/labs/685716
ID: `9266c05ceef37476` | Provenance: `extracted_page`

Previous

Next

