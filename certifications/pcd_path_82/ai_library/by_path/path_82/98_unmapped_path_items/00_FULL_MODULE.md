# 98. Unmapped Path Items

- Path: `82` | Module ID: `unmapped_path_items`
- Submodules: 1 | Total chunks: 255

## Tabla de contenidos

- 99. Overview (`page`, 255 chunks)

## 99. Overview (`page`)
Sources: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701, https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716, https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737, https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674, https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `7888d9c527e14756` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701

#### Checkpoints

Create and test a simple Python Flask web application

Check my progress

/ 30

Use Firestore for the books database

Check my progress

/ 30

Use Cloud Storage for book covers

Check my progress

/ 40

Create and test a simple Python Flask web application

Check my progress

/ 30

Use Firestore for the books database

Check my progress

/ 30

Use Cloud Storage for book covers

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Cloud Client Libraries](https://cloud.google.com/apis/docs/client-libraries-explained) are the recommended method for calling Google Cloud APIs from your applications. Cloud Client Libraries use the natural conventions and style of the programming language that you're using for your application. Cloud Client Libraries handle low-level communication with the server, including authentication and retry logic.

[Firestore](https://cloud.google.com/firestore/docs/) is a fast, fully managed, serverless, NoSQL document database built for automatic scaling, high performance, and ease of application development.

[Cloud Storage](https://cloud.google.com/storage/docs/) is a unified object storage that lets you serve, analyze, and archive data anywhere in the world.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `9aae9ea4e716dbc8` | Provenance: `extracted_page`

In this lab, you create a [Python](https://www.python.org/) application that manages a list of books. You're able to add, edit, and delete books, collecting data like author, title, and description. The initial application stores the data in an in-memory Python dictionary, which causes all books to be lost when the application crashes.

You modify this application to store all the book data in Firestore, and then add the ability to store a cover image for a book, which you persist in Cloud Storage.

### What you will learn

In this lab, you learn to:

- Create a simple Python [Flask](https://flask.palletsprojects.com/) web application.
- Create a Firestore database to store application data.
- Create a Cloud Storage bucket for storing images for use in the application.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `a8b3ab52b3a2325a` | Provenance: `extracted_page`

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `6932d409690e12a4` | Provenance: `extracted_page`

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

## Task 1. Create and test a simple Python Flask web application

In this task, you create and test a Python application used to store a list of books.

**Note:** For most languages, indentation is used to make code more readable. Python uses indentation to indicate a block of code, so indentation must be correct. The number of spaces used for indentation must be consistent. Mixing space and tabs for indentation can also cause issues. **This lab uses four spaces for Python indentation.**

### Confirm that Cloud Shell is authorized

1. To confirm that Cloud Shell is authorized, in Cloud Shell, run the following command:

gcloud auth list
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the app directory

To create the app directory, run the following command:

mkdir ~/bookshelf

The application files are created in the `~/bookshelf` directory.

### Specify and install the requirements

A Python requirements file is a simple text file that lists the dependencies required by your project. To start, there are three modules we need in our requirements file.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `ed7754e427f8717a` | Provenance: `extracted_page`

Our app is written with [Flask](https://pythonbasics.org/what-is-flask-python/), a web framework module that makes it simple to design web applications by using Python. We run the application by using [Gunicorn](https://gunicorn.org/), a Python HTTP server that runs on Linux. Finally, [Cloud Logging](https://cloud.google.com/logging) is used to log information from our application.

1. To create the **requirements** file, run the following command:

cat > ~/bookshelf/requirements.txt <<EOF
   Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   EOF

The *requirements.txt* file specifies the versions of Flask, Gunicorn, and the Google Cloud logger that are used by the application.
2. To install the selected versions of the dependencies, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

[pip](https://pypi.org/project/pip/) is the package installer for Python. This `pip3` command installs the packages specified in the *requirements.txt* file for use with Python version 3.

### Create the books database implementation

1. To create the *books database* code, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `f904231b1329620a` | Provenance: `extracted_page`

cat > ~/bookshelf/booksdb.py <<EOF
   db = {} # global in-memory python dictionary, key should always be a string
   next\_id = 1 # next book ID to use
   def get\_next\_id():
   """
   Return the next ID. Automatically increments when retrieving one.
   """
   global next\_id
   id = next\_id
   #next ID is 1 higher
   next\_id = next\_id + 1
   #return a string version of the ID
   return str(id)
   def read(book\_id):
   """
   Return the details for a single book.
   """
   #retrieve a book from the database by ID
   data = db[str(book\_id)]
   return data
   def create(data):
   """
   Create a new book and return the book details.
   """
   #get a new ID for the book
   book\_id = get\_next\_id()
   #set the ID in the book data
   data['id'] = book\_id
   #store book in database
   db[book\_id] = data
   return data
   def update(data, book\_id):
   """
   Update an existing book, and return the updated book's details.
   """
   #book ID should always be a string
   book\_id\_str = str(book\_id)
   #add ID to the book data
   data['id'] = book\_id\_str
   #update book in the database
   db[book\_id\_str] = data
   return data
   def delete(book\_id):
   """
   Delete a book in the database.
   """
   #remove book from database
   del db[str(book\_id)]
   #no return required
   def list():
   """
   Return a list of all books in the database.
   """
   #empty list of books
   books = []
   #retrieve each item in database and add to the list
   for k in db:
   books.append(db[k])
   #return the list
   return books
   EOF

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `71ff2c730a8e64ea` | Provenance: `extracted_page`

Books are being stored in a Python [dictionary](https://docs.python.org/3/tutorial/datastructures.html#dictionaries), which is a data structure for storing key-value pairs. The key must be unique, so the `get_next_id()` function creates a new ID each time it's called.

The `read(book_id)` function retrieves the item corresponding to the provided book\_id.

The `create(data)` function adds the book to the database by getting a new ID, storing that ID in the data for the book, and then storing the data entry in the dictionary.

The `update(data, book_id)` function updates the book in the database by storing the provided ID in the data for the book, and then storing the data entry in the dictionary.

The `delete(book_id)` function removes the entry in the database with the provided book\_id key.

The `list()` function returns a Python list that contains each book in the database. It retrieves this list by looping through the dictionary and retrieving each item. Each item stores its ID by using the `id` key.

### Create the HTML template files

[Templates](https://flask.palletsprojects.com/en/stable/tutorial/templates/) are files that contain both static data and placeholders for dynamic data. You render a template to produce a final HTML file.

1. To create the *base template*, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `e6aa13ef4c7f888f` | Provenance: `extracted_page`

mkdir ~/bookshelf/templates
   cat > ~/bookshelf/templates/base.html <<EOF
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
   <ul class="nav navbar-nav">
   <li><a href="/">Books</a></li>
   </ul>
   </div>
   </div>
   <div class="container">
   {% block content %}{% endblock %}
   </div>
   </body>
   </html>
   EOF

Each page in the application has the same basic layout with a different body. Each of the three main templates (list, view, form) extends this base template by specifying the content to go in the center of the page.
2. To create the *list template*, run the following command:

cat > ~/bookshelf/templates/list.html <<EOF
   {% extends "base.html" %}
   {% block content %}
   <h3>Books</h3>
   <a href="/books/add" class="btn btn-success btn-sm">
   <i class="glyphicon glyphicon-plus"></i>
   Add book
   </a>
   {% for book in books %}
   <div class="media">
   <a href="/books/{{book.id}}">
   <div class="media-body">
   <h4>{{book.title}}</h4>
   <p>{{book.author}}</p>
   </div>
   </a>
   </div>
   {% else %}
   <p>No books found</p>
   {% endfor %}
   {% endblock %}
   EOF

The list template loops through the list of books sent to the template and displays the title, author, and link for each book, with the link that takes the user to the view page for that book.
3. To create the *view template*, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `19534e5e9c1d8586` | Provenance: `extracted_page`

cat > ~/bookshelf/templates/view.html <<EOF
   {% extends "base.html" %}
   {% block content %}
   <h3>Book</h3>
   <div class="btn-group">
   <a href="/books/{{book.id}}/edit" class="btn btn-primary btn-sm">
   <i class="glyphicon glyphicon-edit"></i>
   Edit book
   </a>
   <a href="/books/{{book.id}}/delete" class="btn btn-danger btn-sm">
   <i class="glyphicon glyphicon-trash"></i>
   Delete book
   </a>
   </div>
   <div class="media">
   <div class="media-body">
   <h4 class="book-title">
   {{book.title}}
   <small>{{book.publishedDate}}</small>
   </h4>
   <h5 class="book-author">By {{book.author|default('Unknown', True)}}</h5>
   <p class="book-description">{{book.description}}</p>
   </div>
   </div>
   {% endblock %}
   EOF

The view template shows the book details: the title, author, date published, and description. It also provides two buttons: one to edit the book (sending the user to the form template), and one to delete the book (which deletes the book and sends the user back to the book list).
4. To create the *form template*, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `3a242727b33d75f4` | Provenance: `extracted_page`

cat > ~/bookshelf/templates/form.html <<EOF
   {# [START form] #}
   {% extends "base.html" %}
   {% block content %}
   <h3>{{action}} book</h3>
   <form method="POST" enctype="multipart/form-data">
   <div class="form-group">
   <label for="title">Title</label>
   <input type="text" name="title" id="title" value="{{book.title}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="author">Author</label>
   <input type="text" name="author" id="author" value="{{book.author}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="publishedDate">Date Published</label>
   <input type="text" name="publishedDate" id="publishedDate" value="{{book.publishedDate}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="description">Description</label>
   <textarea name="description" id="description" class="form-control">{{book.description}}</textarea>
   </div>
   <button type="submit" class="btn btn-success">Save</button>
   </form>
   {% endblock %}
   {# [END form] #}
   EOF

The form template serves two purposes. When updating a book, the template displays the current book details in editable boxes. When the *Save* button is clicked, the updated form fields are saved into the database.

When creating a new book, the book details boxes start empty. When the *Save* button is clicked, the book data is saved into the database as a new book.

### Create the main code file

1. To create the *main code* file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `3fac9e96297269b9` | Provenance: `extracted_page`

cat > ~/bookshelf/main.py <<EOF
   from flask import current\_app, Flask, redirect, render\_template
   from flask import request, url\_for
   import logging
   from google.cloud import logging as cloud\_logging
   import booksdb
   app = Flask(\_\_name\_\_)
   app.config.update(
   SECRET\_KEY='secret', # don't store SECRET\_KEY in code in a production app
   MAX\_CONTENT\_LENGTH=8 \* 1024 \* 1024,
   )
   app.debug = True
   app.testing = False
   #configure logging
   if not app.testing:
   logging.basicConfig(level=logging.INFO)
   #attach a Cloud Logging handler to the root logger
   client = cloud\_logging.Client()
   client.setup\_logging()
   def log\_request(req):
   """
   Log request
   """
   current\_app.logger.info('REQ: {0} {1}'.format(req.method, req.url))
   @app.route('/')
   def list():
   """
   Display all books.
   """
   log\_request(request)
   #get list of books
   books = booksdb.list()
   #render list of books
   return render\_template('list.html', books=books)
   @app.route('/books/<book\_id>')
   def view(book\_id):
   """
   View the details of a specified book.
   """
   log\_request(request)
   #retrieve a specific book
   book = booksdb.read(book\_id)
   #render book details
   return render\_template('view.html', book=book)
   @app.route('/books/add', methods=['GET', 'POST'])
   def add():
   """
   If GET, show the form to collect details of a new book.
   If POST, create the new book based on the specified form.
   """
   log\_request(request)
   #Save details if form was posted
   if request.method == 'POST':
   #get book details from form
   data = request.form.to\_dict(flat=True)
   #add book
   book = booksdb.create(data)
   #render book details
   return redirect(url\_for('.view', book\_id=book['id']))
   #render form to add

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `548848c18435c354` | Provenance: `extracted_page`

book
   return render\_template('form.html', action='Add', book={})
   @app.route('/books/<book\_id>/edit', methods=['GET', 'POST'])
   def edit(book\_id):
   """
   If GET, show the form to collect updated details for a book.
   If POST, update the book based on the specified form.
   """
   log\_request(request)
   #read existing book details
   book = booksdb.read(book\_id)
   #Save details if form was posted
   if request.method == 'POST':
   #get book details from form
   data = request.form.to\_dict(flat=True)
   #update book
   book = booksdb.update(data, book\_id)
   #render book details
   return redirect(url\_for('.view', book\_id=book['id']))
   #render form to update book
   return render\_template('form.html', action='Edit', book=book)
   @app.route('/books/<book\_id>/delete')
   def delete(book\_id):
   """
   Delete the specified book and return to the book list.
   """
   log\_request(request)
   #delete book
   booksdb.delete(book\_id)
   #render list of remaining books
   return redirect(url\_for('.list'))
   #this is only used when running locally
   if \_\_name\_\_ == '\_\_main\_\_':
   app.run(host='127.0.0.1', port=8080, debug=True)
   EOF

*main.py* is the entry point for the application. The file implements the Flask application, which specifies the web URL routing, renders the templates, and manages the book database. Feel free to examine the code, which is well commented.

### Try the application

1. To check the contents of the bookshelf directory, run the following command:

cd ~
   ls -R bookshelf

You should see a list that contains two Python files, a requirements file, and four template files:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `043b12410ddab832` | Provenance: `extracted_page`

bookshelf:
   booksdb.py main.py requirements.txt templates
   bookshelf/templates:
   base.html form.html list.html view.html
2. To run the Gunicorn HTTP server, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully created the files, the application should now be hosted on port 8080.
3. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

A new tab is opened in the browser, and the application is running. This is the root URL, which displays a list of all existing books. There are no books yet.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
4. In the application tab, click **+Add book**.
5. Enter a title, author, date, and description for a book, real or imaginary, and then click **Save**.

You're returned to the view page, and your book details are shown. You can edit or delete your book by clicking the appropriate button.
6. At the top of the page, click **Books**.

You're returned to the view page, and any books you have added are shown in the list.

You can navigate the application to add, edit, or delete books if you want.
7. In Cloud Shell, to quit the application, enter `CTRL-C`.

To verify the objective, click **Check my progress**.
Create and test a simple Python Flask web application

## Task 2. Use Firestore for the books database

In this task, you use a Firestore database to store the book data.

The application currently uses an in-memory Python dictionary. The books are lost whenever the app exits or crashes. A better solution is to use Firestore for the persistent database.

### Create the Firestore database

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `7b5014d91e1bd384` | Provenance: `extracted_page`

1. From **Navigation menu** (), navigate to **View All Products > Databases > Firestore**.
2. Click **Create a Firestore database**.
3. Enter **instance-db** as the **Database ID**.
4. Select **Enterprise Edition**.
5. In **Configuration options**, select **Firestore in Native mode**.
6. For **Location type**, click **Region**.

You should **not** use a **Multi-Region** for Firestore in this lab.
7. For **Region**, select , and then click **Create Database**.

**Note:** The exact region  should be selected for the location. If you don't see this region in the dropdown list, check that you have correctly selected **Region**, not Multi-Region, for the **Location Type**.

If there are no regions in the dropdown list, cancel and return to the previous page, and then try the database creation process again.

Creating the database might take a few minutes. Collections in Firestore are automatically created when you add a document to a collection, so you don't need to create a book collection right now.

Creating the Firestore database causes the Firestore API to be enabled.

### Modify the application to require the Python client for Firestore

The [Python client for the Firestore API](https://cloud.google.com/python/docs/reference/firestore/latest) is used to access Firestore data from your applications. This client's package name is *google-cloud-firestore*, and the version to use is *2.21.0*.

1. Modify the application to require version *2.21.0* of the *google-cloud-firestore* package.

**Note:** You can use any file editor you'd like, including nano, vi, and the Cloud Code editor.

2. To install the updated dependency, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Modify the application to store book data in Firestore

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `5e717f5e3ff8347d` | Provenance: `extracted_page`

Now that the application requires the *google-cloud-firestore* package, you can use it in the books database implementation.

With Firestore, the book data is stored in the Firestore database. If your data had a guaranteed unique field that could be used as an ID, you might choose to use that as the ID in Firestore. In this case, the data you're using doesn't have a unique field. Firestore can automatically create the ID for you when you create a new book.

Here's an example of how the Firestore client is used:

from google.cloud import firestore
#get the client
db = firestore.Client(database="instance-db")
#create a new document
data = {"name": "Sue", "role": "treasurer"}
member\_ref = db.collection("members").document()
member\_ref.set(data)
member\_id = member\_ref.get().id
#retrieve a document
member\_ref = db.collection("members").document(member\_id)
member = member\_ref.get()
if member.exists:
print(f"Document data: {member.to\_dict()}")
else:
print("Member not found.")
#update a document
new\_data = {"name": "Sue", "role": "president"}
member\_ref = db.Collection("members").document(member\_id)
member\_ref.set(new\_data)
#get all documents in order
members = db.collection("members").order\_by("name").stream()
for member in members:
print(f"{member.id} => {member.to\_dict()}")
#delete a member
member\_ref = db.Collection("members").document(member\_id)
member\_ref.delete()

Next, you modify the books database implementation to use Firestore.

**Note:** Remember, four spaces should be used for Python indentation.

The current implementation uses a global variable named `db`, which is an in-memory Python dictionary. It also uses the variable `next_id` and the function `get_next_id()`, which creates the IDs for items stored in the dictionary.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `7f9191d48249708c` | Provenance: `extracted_page`

Firestore manages the creation of IDs for you. Use a collection named `books`. You must add the created ID to the Python dictionary that contains the details of a book before you return it to the caller.

**Note:** The hints hide the code changes you need to make. You can try to write the code yourself, or click the hint buttons to get the code to add.

1. In a file editor, open the file `~/bookshelf/booksdb.py`.
2. *Remove* the following lines from the file:

db = {} # global in-memory python dictionary, key should always be a string
   next\_id = 1 # next book ID to use
   def get\_next\_id():
   """
   Return the next ID. Automatically increments when retrieving one.
   """
   global next\_id
   id = next\_id
   #next ID is 1 higher
   next\_id = next\_id + 1
   #return a string version of the ID
   return str(id)

The in-memory database and ID creation functionality are not needed in this implementation.
3. Add code that imports the Firestore client.

4. Create a function that converts a Firestore document to a dictionary.

When you return a book to the caller, you don't want the caller to have to understand Firestore documents. **The interfaces for the books database functions should remain unchanged**, so this implementation continues to return and accept books as Python dictionaries.

The ID for the book must be added to the dictionary before it's returned.

Create a function named `document_to_dict()` which takes a Firestore document as the input parameter and returns a dictionary. The dictionary includes the key-value pairs in the document, and also returns the document ID as the value for the key `id`. If the document does not exist, you should return `None`.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `94cc9c96d4efaeb8` | Provenance: `extracted_page`

5. Modify the `read()` function to retrieve a book from the Firestore collection `books`. Your updated function should call the function `document_to_dict()`.

6. Modify the `create()` function to create a book in the Firestore collection `books`.

7. Modify the `update()` function to update a book in the Firestore collection `books`.

8. Modify the `delete()` function to delete a book in the Firestore collection `books`.

9. Modify the `list()` function to return a list of all books from the Firestore collection `books`, *sorted by title*.

That's it! By updating `booksdb.py`, you modify the app to use Firestore as the database without having to change the calling code.

### Test the updated application

1. In Cloud Shell, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully updated the files, the application should now be hosted on port 8080.

**Note:** If you're getting an import error, ensure that you have used pip3 to install the updated requirements that now include the google.cloud.firestore package.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

There are no books in the database because books were being stored into an in-memory dictionary.
3. In the application tab, click **+Add book**.
4. Enter the following information into the form:

| Field | Value |
   | --- | --- |
   | Title | Hamlet |
   | Author | William Shakespeare |
   | Date Published | 1603 |
   | Description | A prince contemplates life, death, and revenge, but mostly just makes puns. |
5. Click **Save**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `30503b470dd9f5b9` | Provenance: `extracted_page`

You're returned to the view page, and your book details are shown.
6. At the top of the page, click **Books**.

You're returned to the list page, and *Hamlet* is shown in the list.

**Note:** You can add other books if you want, but do not modify Hamlet, which is needed for the next task.
7. In the Google Cloud console, in the **Navigation menu** (), click **Firestore**.

**Note:** Even if you're already on the Firestore console page, you might need to navigate to the page again to see the database.
8. Click **instance-db**.

You should see that a document has been created in the *books* collection for *Hamlet*.
9. In Cloud Shell, to quit the application, enter `CTRL-C`.

### Troubleshooting task 2

Errors that are encountered in your application are currently printed in Cloud Shell. If your application is not working or saving the data to Firestore, use the error information to debug and fix the issue.

If you are having problems getting the books database code to work, the command in the following hint provides a command to replace the entire *booksdb.py* file with working code.

To verify the objective, click **Check my progress**.
Use Firestore for the books database

## Task 3. Use Cloud Storage for book covers

In this task, you use Cloud Storage to store cover images for the books.

A database is typically not the right location to store images. You can't store files in Cloud Shell, because you would want to eventually host the application somewhere else. Cloud Storage is a perfect solution for storing assets that you want to share. Cloud Storage is the primary object store for Google Cloud.

### Create the Cloud Storage bucket

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `967047a9032bce89` | Provenance: `extracted_page`

To use Cloud Storage, you need to create a [Cloud Storage bucket](https://cloud.google.com/storage/docs/buckets), which is a basic container to hold your data.

1. In the Google Cloud console, in the **Navigation menu** (), click **Cloud Storage > Buckets**.
2. Click **+Create**.
3. For the bucket name, use:

{{{ project\_0.project\_id | project\_id }}}-covers
4. Click **Continue**.
5. Select **Region**.
6. Select .
7. Click **Continue**.
8. Leave the storage class unchanged, and click **Continue**.
9. Clear **Enforce public access prevention on this bucket**.

You're leaving the **Access Control** as **Uniform**, which uses bucket-level permissions for all objects added to the bucket.
10. Click **Create**.

To allow the covers to be visible in the application, you must allow all users to read objects within the bucket.
11. Select the **Permissions** tab and then click **Grant Access**.
12. For **New principals**, enter **allUsers**.
13. For role, select **Cloud Storage Legacy > Storage Legacy Object Reader**.

**Note:** The **Cloud Storage > Storage Object Viewer** role includes permission to list objects in a bucket, which is not needed for this application. The **Cloud Storage Legacy > Storage Legacy Object Reader** role only permits the retrieval of objects, which is more appropriate for this use case.
14. Click **Save**.
15. If you're asked for confirmation, click **Allow Public Access**.

### Update the requirements file

1. In Cloud Shell, in a file editor, open the file `~/bookshelf/requirements.txt`.
2. In the `~/bookshelf/requirements.txt` file, add the following line:

google-cloud-storage==2.17.0

The requirements.txt file should now look like this:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `006f97b33da0d3d0` | Provenance: `extracted_page`

Flask==3.1.1
   gunicorn==23.0.0
   google-cloud-logging==3.12.1
   google-cloud-firestore==2.21.0
   google-cloud-storage==2.17.0
3. Save the file.
4. To install the updated dependency, in Cloud Shell, run the following command:

pip3 install -r ~/bookshelf/requirements.txt --user

### Create code that uploads images to Cloud Storage

The `storage.py` file contains code to upload a cover image to Cloud Storage.

1. To create the `storage.py` file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `a523cd5b526ae029` | Provenance: `extracted_page`

cat > ~/bookshelf/storage.py <<EOF
   from \_\_future\_\_ import absolute\_import
   import datetime
   import os
   from flask import current\_app
   from werkzeug.exceptions import BadRequest
   from werkzeug.utils import secure\_filename
   from google.cloud import storage
   def \_check\_extension(filename, allowed\_extensions):
   """
   Validates that the filename's extension is allowed.
   """
   \_, ext = os.path.splitext(filename)
   if (ext.replace('.', '') not in allowed\_extensions):
   raise BadRequest(
   '{0} has an invalid name or extension'.format(filename))
   def \_safe\_filename(filename):
   """
   Generates a safe filename that is unlikely to collide with existing
   objects in Cloud Storage.
   filename.ext is transformed into filename-YYYY-MM-DD-HHMMSS.ext
   """
   filename = secure\_filename(filename)
   date = datetime.datetime.utcnow().strftime("%Y-%m-%d-%H%M%S")
   basename, extension = filename.rsplit('.', 1)
   return "{0}-{1}.{2}".format(basename, date, extension)
   def upload\_file(file\_stream, filename, content\_type):
   """
   Uploads a file to a given Cloud Storage bucket and returns the public url
   to the new object.
   """
   \_check\_extension(filename, current\_app.config['ALLOWED\_EXTENSIONS'])
   filename = \_safe\_filename(filename)
   #build the name of the bucket
   bucket\_name = os.getenv('GOOGLE\_CLOUD\_PROJECT') + '-covers'
   client = storage.Client()
   #create a bucket object
   bucket = client.bucket(bucket\_name)
   #create an object in the bucket for the specified path
   blob = bucket.blob(filename)
   #upload the contents of the string into the object
   blob.upload\_from\_string(
   file\_stream,
   content\_type=content\_type)
   #get the public URL for the object, which is used for storing a reference

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `308581adec85f4e4` | Provenance: `extracted_page`

#to the image in the database and displaying the image in the app
   url = blob.public\_url
   return url
   def upload\_image(img):
   """
   Upload the user-uploaded file to Cloud Storage and retrieve its
   publicly accessible URL.
   """
   if not img:
   return None
   public\_url = upload\_file(
   img.read(),
   img.filename,
   img.content\_type
   )
   return public\_url
   EOF

The `upload_file()` function accepts a file stream, a filename, and the content type of the file. The filename's extension is first validated against an approved list of extensions that is created in a future step. The filename is then appended with the current date and time, so that book images that use the same filename when uploading won't conflict. The rest of the function interacts with Cloud Storage.

The bucket name is first built by using the project ID:

bucket\_name = os.getenv('GOOGLE\_CLOUD\_PROJECT') + '-covers'

Next, a reference to an object for the specified bucket and filename is created, and the contents of the image file are uploaded:

client = storage.Client()
   #create a bucket object
   bucket = client.bucket(bucket\_name)
   #create an object in the bucket for the specified path
   blob = bucket.blob(filename)

The file data is then uploaded to Cloud Storage, and the file is made public so that it can be displayed in the web app:

#upload the contents of the string into the object
   blob.upload\_from\_string(
   file\_stream,
   content\_type=content\_type)

The URL is then returned so that it can be stored in the book database and used to display the image.

### Modify templates to display book images

A template is rendered with specific data to produce a web page.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `8e4211bab6b3b183` | Provenance: `extracted_page`

The base template doesn't need to be changed, but the content templates (form, list, view) must be changed to display and upload the book covers.

1. In a file editor, open the file `~/bookshelf/templates/form.html`.

The form should be modified to collect the image file.
2. Near the bottom of the form, above the **Save** button control, add the following lines:

<div class="form-group">
   <label for="image">Cover Image</label>
   <input type="file" name="image" id="image" class="form-control"/>
   </div>
   <div class="form-group hidden">
   <label for="imageUrl">Cover Image URL</label>
   <input type="text" name="imageUrl" id="imageUrl" value="{{book.imageUrl}}" class="form-control"/>
   </div>

The *image* input allows the user to upload an image file, and also displays the current image. The *imageUrl* input is hidden, but it stores the public URL of the image, which is added to the database entry for the book.

The form should now look like this:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `e06f9e3df96e5f99` | Provenance: `extracted_page`

<form method="POST" enctype="multipart/form-data">
   <div class="form-group">
   <label for="title">Title</label>
   <input type="text" name="title" id="title" value="{{book.title}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="author">Author</label>
   <input type="text" name="author" id="author" value="{{book.author}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="publishedDate">Date Published</label>
   <input type="text" name="publishedDate" id="publishedDate" value="{{book.publishedDate}}" class="form-control"/>
   </div>
   <div class="form-group">
   <label for="description">Description</label>
   <textarea name="description" id="description" class="form-control">{{book.description}}</textarea>
   </div>
   <div class="form-group">
   <label for="image">Cover Image</label>
   <input type="file" name="image" id="image" class="form-control"/>
   </div>
   <div class="form-group hidden">
   <label for="imageUrl">Cover Image URL</label>
   <input type="text" name="imageUrl" id="imageUrl" value="{{book.imageUrl}}" class="form-control"/>
   </div>
   <button type="submit" class="btn btn-success">Save</button>
   </form>
3. Save the file.
4. In a file editor, open the file `~/bookshelf/templates/view.html`.

The book image should be displayed to the left of the book information.
5. After the line `<div class="media">`, add the following lines:

<div class="media-left">
   {% if book.imageUrl %}
   <img class="book-image" src="{{book.imageUrl}}" width="128" height="192" alt="book cover">
   {% else %}
   <img class="book-image" src="https://storage.googleapis.com/cloud-training/devapps-foundations/no-cover.png" width="128" height="192" alt="no book cover">
   {% endif %}
   </div>

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `c061e24a36f84305` | Provenance: `extracted_page`

This adds a new section to the left of the book details. If the book image exists, it displays that image in this section. Otherwise, it displays a placeholder image.

The `media` div now looks like this:

<div class="media">
   <div class="media-left">
   {% if book.imageUrl %}
   <img class="book-image" src="{{book.imageUrl}}" width="128" height="192" alt="book cover">
   {% else %}
   <img class="book-image" src="https://storage.googleapis.com/cloud-training/devapps-foundations/no-cover.png" width="128" height="192" alt="no book cover">
   {% endif %}
   </div>
   <div class="media-body">
   <h4 class="book-title">
   {{book.title}}
   <small>{{book.publishedDate}}</small>
   </h4>
   <h5 class="book-author">By {{book.author|default('Unknown', True)}}</h5>
   <p class="book-description">{{book.description}}</p>
   </div>
   </div>
6. Save the file.
7. In a file editor, open the file `~/bookshelf/templates/list.html`.

The book image should now be displayed to the left of each book in the list.
8. After the line `<a href="/books/{{book.id}}">`, add the following lines:

<div class="media-left">
   {% if book.imageUrl %}
   <img src="{{book.imageUrl}}" width="128" height="192" alt="book cover">
   {% else %}
   <img src="https://storage.googleapis.com/cloud-training/devapps-foundations/no-cover.png" width="128" height="192" alt="no book cover">
   {% endif %}
   </div>

This contains the same code that you added to the view template.

### Modify main.py

The main code file should upload the image to Cloud Storage when the form is posted, and the image URL should be added to the book data.

1. In a file editor, open the file `~/bookshelf/main.py`.
2. After the import for `booksdb`, add the following line:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `27d7d5aded05f511` | Provenance: `extracted_page`

import storage
3. After the import lines, add the `upload_image_file()` method:

def upload\_image\_file(img):
   """
   Upload the user-uploaded file to Cloud Storage and retrieve its
   publicly accessible URL.
   """
   if not img:
   return None
   public\_url = storage.upload\_file(
   img.read(),
   img.filename,
   img.content\_type
   )
   current\_app.logger.info(
   'Uploaded file %s as %s.', img.filename, public\_url)
   return public\_url

This function calls the library function you created in `storage.py` to upload the cover file to Cloud Storage. It returns the public URL for the uploaded file.
4. Add the following line to the `app.config.update` section:

ALLOWED\_EXTENSIONS=set(['png', 'jpg', 'jpeg', 'gif']),

This limits the extensions that are allowed when uploading a book cover. The configuration should now look like this:

app.config.update(
   SECRET\_KEY='secret',
   MAX\_CONTENT\_LENGTH=8 \* 1024 \* 1024,
   ALLOWED\_EXTENSIONS=set(['png', 'jpg', 'jpeg', 'gif']),
   )
5. In the `add()` function, after the `data = request.form.to_dict(flat=True)` line, add the following code:

image\_url = upload\_image\_file(request.files.get('image'))
   #If an image was uploaded, update the data to point to the image.
   if image\_url:
   data['imageUrl'] = image\_url

This code calls the upload\_image\_file function to upload the image that was added in the form. It also adds the image URL to the book data.
6. In the `edit()` function, after the `data = request.form.to_dict(flat=True)` line, add the following code:

image\_url = upload\_image\_file(request.files.get('image'))
   #If an image was uploaded, update the data to point to the image.
   if image\_url:
   data['imageUrl'] = image\_url

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `bfd6d02e5894c532` | Provenance: `extracted_page`

This is the same code you added to the `add()` function.
7. Save the file.

### Test the updated application

1. In Cloud Shell, run the following command:

cd ~/bookshelf; ~/.local/bin/gunicorn -b :8080 main:app

If you have successfully updated the files, the application should now be hosted on port 8080.

**Note:** If asked to authorize Cloud Shell, click **Authorize**.
2. To run the application in the web browser, click **Web Preview**, and then select **Preview on port 8080**.

The books that were added when the application used Firestore should be displayed. Each book shows the placeholder cover image, because image URLs were not previously added to the database.
3. Click **Hamlet**, and then click **Edit book**.
4. Right-click this *Hamlet* book cover image, and save it to your computer as **hamlet.png**:
5. In the Bookshelf app, for **Cover Image**, click **Choose File**.
6. Select the file that you downloaded (hamlet.png), and click **Open**.
7. Click **Save**.

The book image for *Hamlet* should now be displayed.
8. In the Google Cloud console, in the **Navigation menu** (), click **Cloud Storage > Buckets**.
9. Click the bucket name (-covers).

The cover image is saved to Cloud Storage.

To verify the objective, click **Check my progress**.
Use Cloud Storage for book covers

## Congratulations!

You successfully tested an application in Cloud Shell. You modified the application to use Cloud Client Libraries to store its data in Firestore and to store images in Cloud Storage.

### Next Steps/Learn More

- Learn more about [application development](https://cloud.google.com/learn/training/application-development) on Google Cloud.
- Explore the [Google for Developers YouTube channel](https://www.youtube.com/@GoogleDevelopers).

## End your lab

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685701
ID: `7ea0d046fef5ff2f` | Provenance: `extracted_page`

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

**Lab Last Tested November 12, 2026**

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `2af1786202e88f90` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `53df4d7fc45aaf2a` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `82e4125fcaaef710` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `139f9f0245b385df` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `23aeb93aa1918459` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `dea3eeb419fce586` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `8620b0fc7067c90c` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `cb1a42c3174a4831` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `7d1a7675a3869962` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `676bb897c32afa8f` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `8551053aa68d90d3` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `4e1f90abd6f23cd6` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `b885afe0b11da364` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `bbf72ca0512c6611` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `43248bfe4019a85d` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `4f605353cb4ee26b` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `24ba5e121edfb077` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `54250e93c641fdc4` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `944a008eb589715d` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `376999cf4022eb3c` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `f65c7defba928171` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `5a2144e865b4fe56` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `a9fb2389f15843d4` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `a88eafb5dd30aef8` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `0cf0f248ae01425b` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `012c9ea5558fa3d1` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `155e75e03d767b3d` | Provenance: `extracted_page`

In this task, you create a user profile for logged-in users. A preferred language can be selected for the user.

The profile will be stored in a [Firestore collection](https://firebase.google.com/docs/firestore/data-model#collections) named `profiles`. A default profile with a preferred language of English will be used until the user updates the profile.

### Add functions to read and update profiles

The `profiledb.py` file contains code to read and update user profiles. The email address of the user will be used as the profile key. In this implementation, the only item in the profile will be the preferred language.

1. To create the `profiledb.py` file, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `9d9f34ab86fc990a` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `12560bb31ba36589` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `ea5007bdd3ac46e5` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `2685f79ccf4a2b09` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `d8a109cb68b45ca3` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `8ccebaceda96f28e` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685716
ID: `7492158b056ee8bc` | Provenance: `extracted_page`

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `cb24fc65c3090e0e` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `d1ec79ca30552f5f` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `5c179b361b51aea3` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `27d6c87d6d023833` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `221d05b0b7ba0334` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `ae25f724165e457e` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `301dc0a9dc28f700` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `b588b848cadba238` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `a933d88e9410acd9` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `43e513da1df21203` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `97b081df37110e8b` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `555e9f2c86ebb429` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `fa569db3eca75cf1` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `11a2c70b6aa8eced` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `1946df3fdc53eb07` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `9a78aeb1d09d15a4` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `d02eb24477e311ae` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `d7602223eb75520c` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `0383fc33c44d5aa1` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `4d1162e993908ea9` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `7362455a7ac92990` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910334/labs/685737
ID: `639e69ae5507187c` | Provenance: `extracted_page`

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `e9b7d22f768175b0` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674

#### Checkpoints

Create cloud storage buckets

Check my progress

/ 10

Create the Firestore composite index

Check my progress

/ 10

Create the cloud tasks queue

Check my progress

/ 10

Deploy the Cloud Run services

Check my progress

/ 10

Create a function to parse the Cloud Vision response

Check my progress

/ 10

Create the workflow

Check my progress

/ 10

Create a trigger to start the workflow

Check my progress

/ 10

Test the add image workflow

Check my progress

/ 10

Add a scheduled job to create the collage

Check my progress

/ 10

Trigger a service to delete image files and metadata

Check my progress

/ 10

Create cloud storage buckets

Check my progress

/ 10

Create the Firestore composite index

Check my progress

/ 10

Create the cloud tasks queue

Check my progress

/ 10

Deploy the Cloud Run services

Check my progress

/ 10

Create a function to parse the Cloud Vision response

Check my progress

/ 10

Create the workflow

Check my progress

/ 10

Create a trigger to start the workflow

Check my progress

/ 10

Test the add image workflow

Check my progress

/ 10

Add a scheduled job to create the collage

Check my progress

/ 10

Trigger a service to delete image files and metadata

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `7030f09db8c5251d` | Provenance: `extracted_page`

[Serverless computing](https://cloud.google.com/serverless) on Google Cloud lets you develop and deploy highly scalable applications on a fully managed serverless platform. Services are automatically scaled up and down depending on traffic.

[Service integration](https://cloud.google.com/service-integration) lets you easily integrate your services in an asynchronous, loosely coupled manner, allowing rapid innovation. [Eventarc](https://cloud.google.com/eventarc) lets you build event-driven architectures without requiring infrastructure management. [Workflows](https://cloud.google.com/workflows) lets you easily build reliable applications by orchestrating services and APIs. [Cloud Scheduler](https://cloud.google.com/scheduler) is a fully managed cron job service for scheduling your workloads. [Cloud Tasks](https://cloud.google.com/tasks) is a fully managed service for creating distributed task queues. Eventarc, Workflows, Cloud Scheduler, and Cloud Tasks help you integrate your services while maintaining observability, reliability, and security.

In this lab, you use [Workflows](https://cloud.google.com/workflows) to create a workflow that manages the process of creating thumbnails and extracting metadata from incoming images. [Eventarc](https://cloud.google.com/eventarc) detects when an image is uploaded to a [Cloud Storage](https://cloud.google.com/storage) bucket and starts an execution of your workflow.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `a7d50e39a4fa58e8` | Provenance: `extracted_page`

The workflow calls the [Cloud Vision](https://cloud.google.com/vision) API to analyze the uploaded photo. Cloud Vision determines whether the image is safe, detects text in the image, and provides labels for the image content. The vision data is extracted using a custom function created in [Cloud Run functions](https://cloud.google.com/functions). The extracted data is saved in [Firestore](https://cloud.google.com/firestore), Google Cloud's fully managed serverless document database. The workflow also uses Cloud Tasks to queue a task for creating a thumbnail.

[Cloud Build](https://cloud.google.com/build) is used to build three services that are deployed in [Cloud Run](https://cloud.google.com/run), a serverless platform for running containerized services. One of these services creates a thumbnail in response to the task created by the workflow.

The second service creates a photo collage of the most recent images. The collage service runs on a schedule created in Cloud Scheduler.

The third service is triggered by Eventarc when an image is deleted from the Cloud Storage bucket. This service will remove the metadata and thumbnail image for the deleted image.

### What you will learn

In this lab, you will learn to:

- Asynchronously trigger services and workflows using Eventarc.
- Orchestrate services and APIs using Workflows.
- Manage a distributed task queue using Cloud Tasks.
- Execute services on a schedule using Cloud Scheduler.

## Setup and requirements

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Click the **Start Lab** button. If you need to pay for the lab, a pop-up opens for you to select your payment method.
   On the right is the **Lab setup and access** panel with the following:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `2b09b012b9de0057` | Provenance: `extracted_page`

- The **Open Google Cloud console** button
   - The temporary credentials (username and password) that you must use for this lab
   - Other information, if needed, to step through this lab

Note that the lab timer is located near the top of the page, showing the remaining time.
2. Click **Open Google Cloud console** (or right-click and select **Open Link in Incognito Window** if you are running the Chrome browser).

The lab spins up resources, and then opens another tab that shows the **Sign in** page.

***Tip:*** Arrange the tabs in separate windows, side-by-side.

**Note:** If you see the **Choose an account** dialog, click **Use Another Account**.
3. If necessary, copy the **Username** below and paste it into the **Sign in** dialog.

{{{user\_0.username | "Username"}}}

You can also find the **Username** in the **Lab setup and access** panel.
4. Click **Next**.
5. Copy the **Password** below and paste it into the **Welcome** dialog.

{{{user\_0.password | "Password"}}}

You can also find the **Password** in the **Lab setup and access** panel.
6. Click **Next**.

**Important:** You must use the credentials the lab provides you. Do not use your Google Cloud account credentials.

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

- Accept the terms and conditions.
   - Do not add recovery options or two-factor authentication (because this is a temporary account).
   - Do not sign up for free trials.

After a few moments, the Google Cloud console opens in this tab.

**Note:** To view a menu with a list of Google Cloud products and services, click the **Navigation menu** at the top-left, or type the service or product name in the **Search** field.

### Activate Google Cloud Shell

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `eda58b4580269566` | Provenance: `extracted_page`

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

## Task 1. Enable APIs and create Cloud Storage buckets

In this task, you enable required APIs. You also create two buckets in Cloud Storage: one for uploading images, and one to store images generated by your application.

### Enable APIs

1. To enable the required APIs, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `10c9eba3233a888f` | Provenance: `extracted_page`

gcloud services enable \
   workflows.googleapis.com \
   workflowexecutions.googleapis.com \
   eventarc.googleapis.com \
   tasks.googleapis.com \
   cloudscheduler.googleapis.com \
   storage.googleapis.com \
   vision.googleapis.com \
   run.googleapis.com \
   cloudfunctions.googleapis.com \
   firestore.googleapis.com \
   appengine.googleapis.com \
   cloudbuild.googleapis.com \
   artifactregistry.googleapis.com

This application uses several Google Cloud services, and you must enable each of the APIs for these services.

The APIs being enabled:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `74b2cbd0b7ede11f` | Provenance: `extracted_page`

- The [Workflows API](https://cloud.google.com/workflows/docs/reference/rest) manages the definitions of workflows. A workflow will run the primary process when a new image is uploaded.
   - The [Workflows Executions API](https://cloud.google.com/workflows/docs/reference/executions/rest) manages executions of workflows.
   - The [Eventarc API](https://cloud.google.com/eventarc/docs/reference/rest) manages Eventarc configuration. Eventarc will be used to detect images added to and deleted from a Cloud Storage bucket.
   - The [Cloud Tasks API](https://cloud.google.com/tasks/docs/reference/rest) creates and manages distributed tasks. A task will be created by the workflow to cause a thumbnail to be created.
   - The [Cloud Scheduler API](https://cloud.google.com/scheduler/docs/reference/rest) creates and manages scheduled cron jobs. A scheduled job will be used to create a collage for the latest images.
   - The [Cloud Storage API](https://cloud.google.com/storage/docs/json_api) creates and manages Cloud Storage buckets and objects.
   - The [Cloud Vision API](https://cloud.google.com/vision/docs/reference/rest) enables access to Google's machine learning vision features.
   - The [Cloud Run API](https://cloud.google.com/run/docs/reference/rest) creates and manages Cloud Run services. Cloud Run services are provided to create a thumbnail, delete an image, and create a collage.
   - The [Cloud Functions API](https://cloud.google.com/functions/docs/reference/rest) creates and manages functions. A function is used to extract information from the Cloud Vision response.
   - The [Firestore API](https://cloud.google.com/firestore/docs/reference/rest) creates and manages Firestore databases.
   - The [App Engine

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `cfc2757b69968169` | Provenance: `extracted_page`

API](https://cloud.google.com/appengine/docs/admin-api/reference/rest) creates and manages App Engine applications. The App Engine API is required to enable Firestore.
   - The [Cloud Build API](https://cloud.google.com/build/docs/api/reference/rest) manages application builds.
   - The [Artifact Registry API](https://cloud.google.com/artifact-registry/docs/reference/rest) manages build artifacts and registries.

### Create Cloud Storage buckets

1. In Cloud Shell, create a Cloud Storage bucket for uploading images:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage buckets create \
   --location={{{project\_0.default\_region|set at lab start}}} gs://${UPLOAD\_BUCKET}
   gcloud storage buckets update \
   gs://${UPLOAD\_BUCKET} --uniform-bucket-level-access
   gcloud storage buckets add-iam-policy-binding \
   gs://${UPLOAD\_BUCKET} \
   --member=allUsers --role=roles/storage.objectViewer

These commands create a public regional bucket with uniform access. Each time an image is copied to the bucket, a workflow will be started to analyze the photo and store the metadata and a thumbnail image.
2. Create a second Cloud Storage bucket for images generated by the image applications:

export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage buckets create \
   --location={{{project\_0.default\_region|set at lab start}}} gs://${GENERATED\_BUCKET}
   gcloud storage buckets update \
   gs://${GENERATED\_BUCKET} --uniform-bucket-level-access
   gcloud storage buckets add-iam-policy-binding \
   gs://${GENERATED\_BUCKET} \
   --member=allUsers --role=roles/storage.objectViewer
3. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Storage > Buckets**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `a151870f80659810` | Provenance: `extracted_page`

The two buckets that you created are shown.

Click *Check my progress* to verify the objective.
   Create Cloud Storage buckets

## Task 2. Create the Firestore database

In this task, you create the [Firestore](https://cloud.google.com/firestore) database that will store image metadata.

### Create the database

1. To create the Firestore database, in Cloud Shell, run the following command:

export FIRESTORE\_LOCATION={{{project\_0.default\_region|set at lab start}}}
   gcloud firestore databases create \
   --location=${FIRESTORE\_LOCATION} \
   --type=firestore-native

A Firestore collection named **images** will be used to store image metadata. The collage service will search the database to find the most recent images with thumbnails to create the collage.

After the database is created, you must create an index to support this search.

### Create the Firestore composite index

A [Firestore composite index](https://cloud.google.com/firestore/docs/concepts/index-overview?&_ga=2.264316239.-1547465231.1659479797#composite_indexes) is used when you need a single query to reference multiple fields.

1. To create the composite index, run the following command:

gcloud firestore indexes composite create \
   --collection-group=images \
   --field-config field-path=thumbnail,order=descending \
   --field-config field-path=created,order=descending \
   --async

This index will let the collage service find the most recent images that have thumbnails.

The *--async* parameter indicates that you do not want to wait for the operation to complete.
2. On the Google Cloud console title bar, in the **Search** field, type **Firestore**, click **Search**, and then click **Firestore**.
3. Click on your database id `(default)` and from the left pane click **Indexes**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `5efa8c4ad857b03f` | Provenance: `extracted_page`

You should see that the index on the *images* collection is being created.

**Note:** Creating the search index may take several minutes. You can continue with the lab before the index creation is completed.

Click *Check my progress* to verify the objective.
   Create the Firestore database and composite index

## Task 3. Create the thumbnail task queue

In this task, you create a [Cloud Tasks](https://cloud.google.com/tasks) queue for requesting thumbnail creation by the create-thumbnail service.

1. To create the task queue, in Cloud Shell, enter the following command:

export QUEUE\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud tasks queues create thumbnail-task-queue \
   --location=${QUEUE\_REGION}
2. On the Google Cloud console title bar, in the **Search** field, type **Cloud Tasks**, click **Search**, and then click **Cloud Tasks**.

The queue named *thumbnail-task-queue* has been created.

Click *Check my progress* to verify the objective.
   Create the Cloud Tasks queue

## Task 4. Deploy the Cloud Run services

In this task, you build and deploy the Cloud Run services that will be used by the image application.

### Clone the source code repository

1. In Cloud Shell, clone the git repository:

git clone --depth=1 https://github.com/GoogleCloudPlatform/training-data-analyst
2. Create a soft link shortcut to the root directory for this lab:

ln -s ~/training-data-analyst/courses/orchestration-and-choreography/lab1 ~/code

### Create a repository in Artifact Registry

[Artifact Registry](https://cloud.google.com/artifact-registry) is the next generation of *Container Registry*. You can store build artifacts inside an Artifact Registry repository.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `a9140ad564f414b0` | Provenance: `extracted_page`

1. To create an Artifact Registry repository for [Docker](https://www.docker.com/) images, in Cloud Shell, run the following command:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud artifacts repositories create ${REPO\_NAME} \
   --location=${REPO\_REGION} --repository-format=docker

### Build and deploy the create-thumbnail service

The thumbnail service creates a thumbnail for an uploaded image and stores it in the generated-images bucket.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, Navigate to `~/code/cloud-run/create-thumbnail` and examine the files for the *create-thumbnail* service.

The directory contains three files:

- ***package.json*** holds metadata relevant to building your [Node.js](https://nodejs.org/) application. It defines the command that starts the application (*node index.js*) and specifies the versions of packages used by the code.
   - **Dockerfile** specifies the starting image () and contains the list of commands that are run to build the container image that will host our service. The installation includes installing [Imagemagick](https://imagemagick.org/), which will be used to create thumbnail images from uploaded images.
   - **index.js** contains the code for the service.
3. Click **Open Terminal**.
4. To build the create-thumbnail service Docker image using [Cloud Build](https://cloud.google.com/build), in Cloud Shell, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `11fd9573a1185196` | Provenance: `extracted_page`

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   cd ~/code/cloud-run/create-thumbnail
   gcloud builds submit \
   . \
   --tag ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${THUMBNAIL\_SERVICE\_NAME}

The service is built and stored in the Artifact Registry repository.
5. To deploy the service using [Cloud Run](https://cloud.google.com/run), in Cloud Shell, run the following commands:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/create-thumbnail
   gcloud config set run/region ${THUMBNAIL\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${THUMBNAIL\_SERVICE\_NAME} \
   --image ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${THUMBNAIL\_SERVICE\_NAME} \
   --no-allow-unauthenticated \
   --memory=1Gi \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

The *generated-images* bucket name is passed to the application using an environment variable.

### Build and deploy the collage service

The collage service combines the most recently uploaded images into a collage and stores the collage in the generated images bucket.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/cloud-run/create-collage` and examine the files for the *create-collage* service.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `026842961a9ed686` | Provenance: `extracted_page`

This directory contains three files: *package.json*, *index.js*, and *Dockerfile*.
3. Click **Open Terminal**.
4. To build and deploy the create-collage service Docker image, in Cloud Shell, run the following commands:

export REPO\_NAME=image-app-repo
   export REPO\_REGION={{{project\_0.default\_region|set at lab start}}}
   export COLLAGE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export COLLAGE\_SERVICE\_NAME=create-collage
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/create-collage
   gcloud builds submit \
   . \
   --tag ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${COLLAGE\_SERVICE\_NAME}
   gcloud config set run/region ${COLLAGE\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${COLLAGE\_SERVICE\_NAME} \
   --image ${REPO\_REGION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${REPO\_NAME}/${COLLAGE\_SERVICE\_NAME} \
   --no-allow-unauthenticated \
   --memory=1Gi \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

### Build and deploy the delete image service

The delete image service removes the thumbnail image from the generated images bucket and deletes the image metadata from the database.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/cloud-run/delete-image` and examine the files for the *delete-image* service.

This directory only contains two files: *package.json* and *index.js*. There's no *Dockerfile*.

Instead of building and publishing the container manually, this lab relies on [Google Cloud Buildpacks](https://github.com/GoogleCloudPlatform/buildpacks) to automatically build the container.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `dd8800e6138b00d8` | Provenance: `extracted_page`

Also note that the service parses the request as a [CloudEvent](https://cloud.google.com/eventarc/docs/cloudevents). Eventarc sends events using the standard CloudEvent format.
3. Click **Open Terminal**.
4. To build and deploy the *delete-image* service to *Cloud Run* using *Google Cloud Buildpacks*, in Cloud Shell, run the following commands:

export DELETE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export DELETE\_SERVICE\_NAME=delete-image
   export GENERATED\_IMAGES\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   cd ~/code/cloud-run/delete-image
   npm install
   gcloud config set run/region ${DELETE\_SERVICE\_REGION}
   gcloud config set run/platform managed
   gcloud run deploy ${DELETE\_SERVICE\_NAME} \
   --source . \
   --no-allow-unauthenticated \
   --max-instances=1 \
   --update-env-vars GENERATED\_IMAGES\_BUCKET=${GENERATED\_IMAGES\_BUCKET}

*gcloud run deploy* warns that an *Artifact Registry* Docker repository must be created for images created by *Google Cloud Buildpacks*.
5. When asked if you want to continue, enter `Y`.

### Examine the artifact repositories and Cloud Run services

1. On the Google Cloud console title bar, in the **Search** field, type **Artifact Registry**, click **Search**, and then click **Artifact Registry**.

The repository you created (*image-app-repo*) and the repository created by Google Cloud Buildpacks (*cloud-run-source-deploy*) are in the Artifact Registry.
2. Click **image-app-repo**.

Stored in *image-app-repo* are the Docker images you just built for the *create-collage* and *create-thumbnail* services.
3. Return to **Artifact Registry > Repositories**, and then click **cloud-run-source-deploy**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `ec5cb20be962057e` | Provenance: `extracted_page`

The repository contains the *delete-image* Docker image that was automatically created by Google Cloud Buildpacks.
4. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**.

All three services have been deployed.

Click *Check my progress* to verify the objective.
   Create the repository and deploy the Cloud Run services

## Task 5. Create a function to parse the Cloud Vision response

In this task, you create a [Cloud Run function](https://cloud.google.com/functions) to parse the image data returned by the *Cloud Vision* API.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Editor, navigate to `~/code/cloud-functions/extract-image-metadata` and examine the files for the *extract-image-metadata* function.

The Node.js service contains *index.js* and *package.json* files. Cloud Run functions automatically uses *Buildpacks* to create the container, so no Dockerfile is required.
3. Click **Open Terminal**.
4. To deploy the function, in Cloud Shell, run the following command:

export EXTRACT\_FUNCTION\_REGION={{{project\_0.default\_region|set at lab start}}}
   export EXTRACT\_FUNCTION\_NAME=extract-image-metadata
   cd ~/code/cloud-functions/${EXTRACT\_FUNCTION\_NAME}
   gcloud config set functions/region ${EXTRACT\_FUNCTION\_REGION}
   gcloud functions deploy ${EXTRACT\_FUNCTION\_NAME} \
   --gen2 \
   --source . \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --entry-point=extract\_image\_metadata \
   --trigger-http \
   --no-allow-unauthenticated

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `e3c0b86ad7a0f95d` | Provenance: `extracted_page`

**Note:** If the deploy indicates that repository metadata could not be retrieved, try a few more times until the function deployment works.
5. On the Google Cloud console title bar, in the **Search** field, type **Cloud Run functions**, click **Search**, and then click **Cloud Run functions**.

The *extract-image-metadata* function has been deployed.

Click *Check my progress* to verify the objective.
   Create the function to parse the Cloud Vision response

## Task 6. Create the workflow

In this task, you create a workflow to orchestrate your service and API calls.

1. In Cloud Shell, click **Open Editor**.
2. In Cloud Shell Editor, navigate to `~/code/workflows` and examine the *image-add-workflow.yaml* [YAML](https://yaml.org/) file.

The workflow specifies a series of steps to be performed when the workflow is initiated. Here are the non-logging steps:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `005d7d4902c4b875` | Provenance: `extracted_page`

- *init* assigns variables that will be used in the workflow. *bucket* and *filename* are populated with values passed by Eventarc when the workflow is called. *projectId* gets the project ID value from an environment variable that is automatically populated for a workflow.
   - *imageAnalysisCall* calls the Cloud Vision API to analyze the uploaded image.
   - *extractImageMetadata* calls a Cloud Run function to extract the important information out of the Cloud Vision API call response.
   - *checkSafety* exits the workflow when the Cloud Vision API determines that the image is unsafe.
   - *storeMetadata* calls the Firestore API to store the image metadata.
   - *getThumbnailService* calls a [Cloud Run connector](https://cloud.google.com/workflows/docs/reference/googleapis/run/v2/projects.locations.services/get) to find the URL of the create-thumbnail Cloud Run service.
   - *queueThumbnail* uses a [Cloud Tasks connector](https://cloud.google.com/workflows/docs/reference/googleapis/cloudtasks/v2/projects.locations.queues.tasks/create) to create a task to asynchronously call the thumbnail service.
   - *completed* ends the workflow, returning the identifier of the workflow execution.
3. Click **Open Terminal**.
4. The `workflows-sa` service account and its **roles/iam.serviceAccountUser** self-impersonation permission (so *Cloud Tasks* can send requests using the workflow service account identity) are pre-configured for this lab. To add the remaining workflow permissions, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `6fbef080ec0c7533` | Provenance: `extracted_page`

export WORKFLOWS\_SA=workflows-sa
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/datastore.user" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudtasks.enqueuer" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/logging.logWriter" \
   --condition=None

The roles permit the following functionality:

- **roles/datastore.user** lets the workflow write documents to Firestore.
   - **roles/cloudtasks.enqueuer** lets the workflow create a Cloud Task.
   - **roles/logging.logWriter** lets the workflow log variables to Cloud Logging.
5. To add permissions to call the function and Cloud Run service, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `04dc9c1f8c6649b5` | Provenance: `extracted_page`

export WORKFLOWS\_SA=workflows-sa
   export THUMBNAIL\_SERVICE\_NAME=create-thumbnail
   export THUMBNAIL\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export EXTRACT\_FUNCTION\_NAME=extract-image-metadata
   gcloud functions add-iam-policy-binding ${EXTRACT\_FUNCTION\_NAME} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/cloudfunctions.invoker"
   gcloud run services add-iam-policy-binding ${THUMBNAIL\_SERVICE\_NAME} \
   --region=${THUMBNAIL\_SERVICE\_REGION} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.viewer"
   gcloud run services add-iam-policy-binding ${THUMBNAIL\_SERVICE\_NAME} \
   --region=${THUMBNAIL\_SERVICE\_REGION} \
   --member="serviceAccount:${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"

If asked, Would you like to run this command and additionally grant permission to invoke function [extract-image-metadata] (Y/n)?, enter `Y`.

These additional roles permit the following functionality:

- **roles/cloudfunctions.invoker** lets the workflow call the function that extracts the metadata from the Cloud Vision response.
   - **roles/run.viewer** lets the workflow query the thumbnail service details.
   - **roles/run.invoker** lets the workflow service account call the thumbnail service. The service account will be used by *Cloud Tasks* when calling the service.
6. To deploy the workflow, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `d3ac0f626cfb773d` | Provenance: `extracted_page`

export WORKFLOW\_NAME=image-add-workflow
   export WORKFLOW\_REGION={{{project\_0.default\_region|set at lab start}}}
   export WORKFLOWS\_SA=workflows-sa
   cd ~/code/workflows
   gcloud workflows deploy ${WORKFLOW\_NAME} \
   --source=${WORKFLOW\_NAME}.yaml \
   --location=${WORKFLOW\_REGION} \
   --service-account="${WORKFLOWS\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com"

**Note:** If the command fails with Workflows service agent does not exist. Re-deploy the workflow.
7. On the Google Cloud console title bar, in the **Search** field, type **Workflows**, click **Search**, and then click **Workflows**.
8. Click the **Pin** icon next to **Workflows**.
9. Click **image-add-workflow**, and then click the **Source** tab.

The left pane displays the code for the workflow, and the right pane displays a flow visualization for the steps of the workflow.

Click *Check my progress* to verify the objective.
   Create the workflow

## Task 7. Create an Eventarc trigger to start the workflow

In this task, you will create an [Eventarc](https://cloud.google.com/eventarc) trigger that runs the workflow when a file is added to the *uploaded-images* bucket.

1. The `workflow-trigger-sa` service account is pre-configured for this lab. To grant it the necessary permissions, in Cloud Shell, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `7604d5a58987d9f6` | Provenance: `extracted_page`

export WORKFLOW\_TRIGGER\_SA=workflow-trigger-sa
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member="serviceAccount:${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/workflows.invoker" \
   --condition=None
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member "serviceAccount:${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver" \
   --condition=None

These commands grant the *workflow-trigger-sa* service account roles to receive events and invoke workflows.
2. To grant the Cloud Storage service account permission to create events, run the following commands:

export PROJECT\_NUMBER=$(gcloud projects describe $GOOGLE\_CLOUD\_PROJECT --format="value(projectNumber)")
   gcloud beta services identity create --service=storage.googleapis.com --project=$GOOGLE\_CLOUD\_PROJECT
   gcloud projects add-iam-policy-binding $GOOGLE\_CLOUD\_PROJECT \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role='roles/pubsub.publisher' \
   --condition=None

These commands retrieve the Cloud Storage service account and add the permission to publish Pub/Sub events.
3. To create the trigger, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `cbb195643c0018c9` | Provenance: `extracted_page`

export WORKFLOW\_TRIGGER\_REGION={{{project\_0.default\_region|set at lab start}}}
   export WORKFLOW\_NAME=image-add-workflow
   export WORKFLOW\_REGION={{{project\_0.default\_region|set at lab start}}}
   export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export WORKFLOW\_TRIGGER\_SA=workflow-trigger-sa
   gcloud eventarc triggers create image-add-trigger \
   --location=${WORKFLOW\_TRIGGER\_REGION} \
   --destination-workflow=${WORKFLOW\_NAME} \
   --destination-workflow-location=${WORKFLOW\_REGION} \
   --event-filters="type=google.cloud.storage.object.v1.finalized" \
   --event-filters="bucket=${UPLOAD\_BUCKET}" \
   --service-account="${WORKFLOW\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com"

This trigger will call the workflow whenever a file is written to the *uploaded-images* bucket.

**Note:** If you receive a permissions propagation error when creating the trigger, a permission may not have been propagated to Eventarc yet. Retrying the trigger creation once or twice should work.

Click *Check my progress* to verify the objective.
   Create the Eventarc trigger to start the workflow

## Task 8. Test the add image workflow

In this task, you test the steps that occur when an image is added to the *uploaded-images* bucket.

1. To upload an image to the *uploaded-images* bucket, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=neon.jpg
   gcloud storage cp ~/code/images/${IMAGE\_NAME} gs://${UPLOAD\_BUCKET}

When the upload finishes, Eventarc detects the upload and starts the workflow.
2. In the Google Cloud console, in the **Navigation menu** (), navigate to **Workflows > Workflows**.
3. Click **image-add-workflow**, and then click the **Executions** tab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `f5b45076c4091bb1` | Provenance: `extracted_page`

You should soon see a workflow execution.

**Note:** It may take a minute or two for the execution to start.
4. Click the **execution ID** to open the **Execution Details** page.

This page shows the details of the workflow execution.

The Input pane shows the contents of the Cloud Storage event that was sent by the Eventarc trigger.

The Output pane shows the values that were returned at the end of the workflow.

The Logs pane shows log entries created by the workflow.
5. On the Google Cloud console title bar, in the **Search** field, type **Cloud Run functions**, click **Search**, and then click **Cloud Run functions**.
6. Click **extract-image-metadata**.

This dashboard shows details about the function used to extract the information from the Cloud Vision response.
7. Click the **Logs** tab.

Logged data from the function execution is found here. The labels and text for the image were logged.
8. On the Google Cloud console title bar, in the **Search** field, type **Firestore**, click **Search**, and then click **Firestore**.
9. Click **(default)**.

The images collection should show a document named **neon.jpg** that was written by the workflow. The labels attached to the image and the text found within the image are shown.
10. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**, and then click **create-thumbnail**.

This dashboard shows information about the *create-thumbnail* service.
11. Click the **Logs** tab.

Data logged from the service execution is found here.
12. In Cloud Shell, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `ac2809aa1db2b884` | Provenance: `extracted_page`

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
    export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
    export IMAGE\_NAME=neon.jpg
    echo "uploaded image: https://storage.googleapis.com/${UPLOAD\_BUCKET}/${IMAGE\_NAME}"
    echo "generated image: https://storage.googleapis.com/${GENERATED\_BUCKET}/${IMAGE\_NAME}"
    echo "Listing of generated-images bucket:"
    gcloud storage ls gs://${GENERATED\_BUCKET}

The *generated-images* bucket should have a thumbnail created by the *create-thumbnail* service. You can click the links within Cloud Shell to open a new tab and see the uploaded and generated images.

**Note:** It may take a short time before the generated image shows up in the bucket and listing.

Click *Check my progress* to verify the objective.
    Test the add image workflow

## Task 9. Add a scheduled job to create a collage

In this task, you will create a [Cloud Scheduler](https://cloud.google.com/scheduler) job to periodically create a collage of the most recently uploaded photos.

### Upload images

1. To upload more images to the *uploaded-images* bucket, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   gcloud storage cp ~/code/images/alley.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/desktop.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/rainbow.jpg \
   gs://${UPLOAD\_BUCKET}
   gcloud storage cp ~/code/images/vegas.jpg \
   gs://${UPLOAD\_BUCKET}

The workflow will run for each image, resulting in a thumbnail for each image.
2. The `collage-schedule-sa` service account is pre-configured for this lab. To grant it permission to call the `create-collage` service, run the following commands:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `83147183fe61af2c` | Provenance: `extracted_page`

export COLLAGE\_SCHED\_SA=collage-schedule-sa
   export COLLAGE\_SERVICE=create-collage
   export COLLAGE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   gcloud run services add-iam-policy-binding ${COLLAGE\_SERVICE} \
   --region=${COLLAGE\_SERVICE\_REGION} \
   --member="serviceAccount:${COLLAGE\_SCHED\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"
3. To retrieve the service URL for the *create-collage* service, in Cloud Shell, run the following command:

export SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export SERVICE\_NAME=create-collage
   gcloud run services describe ${SERVICE\_NAME} \
   --platform managed \
   --region ${SERVICE\_REGION} \
   --format 'value(status.url)'

Copy the URL into the clipboard. You will need this URL when creating the scheduled job.
4. On the Google Cloud console title bar, in the **Search** field, type **Cloud Scheduler**, click **Search**, and then click **Cloud Scheduler**.
5. Click **+Create Job**.
6. Specify the following schedule settings:

| Property | Value |
   | --- | --- |
   | Name | **collage-schedule** |
   | Region | *select* |
   | Frequency | **\* \* \* \* \*** |
   | Timezone | search for **UTC** and then select **Coordinated Universal Time (UTC)** |

The frequency specifies the schedule in **unix-cron** format. **\* \* \* \* \*** specifies that the job will run once a minute.

The frequency of once a minute is chosen for ease of testing.
7. Click **Continue**, and then select the **Target type** of **HTTP**.
8. Specify the following execution settings:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `9d3825cffa5d8d1e` | Provenance: `extracted_page`

| Property | Value |
   | --- | --- |
   | URL | *paste the create-collage service URL* |
   | HTTP method | select **POST** |
   | Auth header | select **Add OIDC token** |
   | Service account | select **collage-schedule-sa** |
   | Audience | *paste the create-collage service URL* |
9. Click **Continue**, and then click **Create**.

The *collage-schedule* job is displayed on the Cloud Scheduler Jobs page.

The job should run within a minute.
10. Click **Refresh** until the *collage-schedule* job shows a check mark, indicating success.

Click *Check my progress* to verify the objective.
Add a scheduled job to create the collage

1. In Cloud Shell, run the following commands:

export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=collage.png
   echo "generated collage: https://storage.googleapis.com/${GENERATED\_BUCKET}/${IMAGE\_NAME}"
   echo "Listing of generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}

The *generated-images* bucket should now include the *collage.png* file. You can click the "generated collage" link within Cloud Shell to open a new tab and see the collage.

A file copied into Cloud Storage is available immediately after the file upload process completes, so the link should work immediately after the scheduled job completes. When you list the bucket contents, the file may not show up until a short time later.

## Task 10. Trigger a service to delete image files and metadata

In this task, you will create an Eventarc trigger to remove the associated thumbnail image and remove the Firestore document when an image is deleted from the *uploaded-images* bucket.

### Create service account and manage roles

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `30a2faa7be32faa5` | Provenance: `extracted_page`

1. The `delete-image-trigger-sa` service account is pre-configured for this lab. To grant the *delete-image* trigger the necessary permissions, in Cloud Shell, run the following command:

export DELETE\_TRIGGER\_SA=delete-image-trigger-sa
   export DELETE\_SERVICE\_REGION={{{project\_0.default\_region|set at lab start}}}
   export DELETE\_SERVICE=delete-image
   gcloud projects add-iam-policy-binding ${GOOGLE\_CLOUD\_PROJECT} \
   --member "serviceAccount:${DELETE\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver" \
   --condition=None
   gcloud run services add-iam-policy-binding ${DELETE\_SERVICE} \
   --region=${DELETE\_SERVICE\_REGION} \
   --member="serviceAccount:${DELETE\_TRIGGER\_SA}@${GOOGLE\_CLOUD\_PROJECT}.iam.gserviceaccount.com" \
   --role="roles/run.invoker"

These commands grant the *delete-image-trigger-sa* service account permissions to receive events and invoke the *delete-image* service.
2. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run**, and then click **delete-image**.
3. On the Service details page, click the the **Triggers** tab.
4. Click **+ Add Trigger**, and then select **Cloud Storage trigger**.
5. Specify the following trigger settings:

| Property | Value |
   | --- | --- |
   | Trigger name | **image-delete-trigger** |
   | Event type | select **google.cloud.storage.object.v1.deleted** |
   | Bucket | click **Browse**, then select the **uploaded-images** bucket, and then click **Select** |
   | Service account | select the **delete-image-trigger-sa** service account |
   | Service URL path | **/** |
6. The required Pub/Sub role is pre-configured for this lab (click **Grant** only if prompted).
7. Click **Save Trigger**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `22e55f2f2c262a29` | Provenance: `extracted_page`

This trigger will call the *delete-image* service whenever a file is deleted from the *uploaded-images* bucket.

**Note:** If you get an error message indicating that a region violates a constraint on the trigger resource, it is possible that you have selected the incorrect Cloud Storage bucket. Try the creation process again, and confirm the selection of the uploaded-images bucket.

Click *Check my progress* to verify the objective.
Trigger a service to delete image files and metadata

### Test image deletion

1. To list an image in the Cloud Storage buckets and the corresponding document in Firestore, run the following commands:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   echo "Listing of image in uploaded-images bucket:"
   gcloud storage ls gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}
   echo "Listing of image in generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}/${IMAGE\_NAME}
   echo "Image document in Firestore:"
   curl -q -s -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -X GET "https://firestore.googleapis.com/v1/projects/${GOOGLE\_CLOUD\_PROJECT}/databases/(default)/documents/images/${IMAGE\_NAME}"

These commands display the Cloud Storage and Firestore details for a single image. Next, we remove that image.
2. To delete an image in the *uploaded-images* bucket, run the following command:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   gcloud storage rm gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `6bc2ed38b63c73cf` | Provenance: `extracted_page`

Eventarc will detect the removed file and call the *image-delete* service, which removes the thumbnail and Firestore document.
3. To check whether the thumbnail and Firestore document have been removed, run the same commands you ran earlier:

export UPLOAD\_BUCKET=uploaded-images-${GOOGLE\_CLOUD\_PROJECT}
   export GENERATED\_BUCKET=generated-images-${GOOGLE\_CLOUD\_PROJECT}
   export IMAGE\_NAME=vegas.jpg
   echo "Listing of image in uploaded-images bucket:"
   gcloud storage ls gs://${UPLOAD\_BUCKET}/${IMAGE\_NAME}
   echo "Listing of image in generated-images bucket:"
   gcloud storage ls gs://${GENERATED\_BUCKET}/${IMAGE\_NAME}
   echo "Image document in Firestore:"
   curl -q -s -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET "https://firestore.googleapis.com/v1/projects/${GOOGLE\_CLOUD\_PROJECT}/databases/(default)/documents/images/${IMAGE\_NAME}"

The items have been removed.
4. In the Google Cloud console, in the **Navigation menu** (), navigate to **Cloud Run > Services**, and then click **delete-image**.
5. Click **Logs**.

The logs for the *delete-image* service show that the thumbnail was deleted from the *generated-images* bucket, and the Firestore document was deleted from the database.

## Congratulations!

You successfully used Eventarc to trigger services and workflows. You orchestrated services and APIs using Workflows. You created and used a distributed task queue using Cloud Tasks. Finally, you created a job to run a service using Cloud Scheduler.

### Next Steps/Learn More

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910498/labs/652674
ID: `e7c251eaa473f7de` | Provenance: `extracted_page`

- Learn how you can use [Cloud Run](https://cloud.google.com/run) to build your own applications in our [Application Development with Cloud Run](https://skills.google/course_templates/371) course.
- Find out more about how Google Cloud enables serverless architectures with videos from the [Serverless Expeditions](http://goo.gle/ServerlessExpeditions) team!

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

**Manual Last Updated November 11, 2026**
**Lab Last Tested November 11, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `af3946566a7d5291` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681

#### Checkpoints

Create an HTTP function

Check my progress

/ 35

Create a Cloud Storage function

Check my progress

/ 35

Create function revisions

Check my progress

/ 30

Create an HTTP function

Check my progress

/ 35

Create a Cloud Storage function

Check my progress

/ 35

Create function revisions

Check my progress

/ 30

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Cloud Run functions is the latest version of [Google Cloud Run functions](https://cloud.google.com/functions), Google Cloud's Functions-as-a-Service offering. This version comes with an advanced feature set and is powered by [Cloud Run](https://cloud.google.com/run) and [Eventarc](https://cloud.google.com/eventarc/docs), giving you more advanced control over performance and scalability, and more control around the functions runtime and triggers from over 90+ event sources.

In this lab, you create Cloud Run functions that respond to HTTP requests, and event-driven functions that are triggered by Cloud Storage events. You will also deploy multiple revisions of a Cloud Run function and explore new settings.

### What's New?

This new version of Cloud Run functions provides an enhanced FaaS experience powered by Cloud Run, Cloud Build, Artifact Registry, and Eventarc.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `8d21979422b95302` | Provenance: `extracted_page`

- **Longer request processing:** Run your Cloud Run functions longer than the 5-minute default, making it easier to run longer request workloads such as processing large streams of data from Cloud Storage or BigQuery. For HTTP functions, this is up to 60 minutes. For event-driven functions, this is up to 10 minutes.
- **Larger instances:** Take advantage of up to 16 GB of RAM and 4 vCPUs on Cloud Run functions allowing larger in-memory, compute-intensive, and more parallel workloads.
- **Concurrency:** Process up to 1000 concurrent requests with a single function instance, minimizing cold starts and improving latency when scaling.
- **Minimum instances:** Provide for pre-warmed instances to cut your cold starts and make sure the bootstrap time of your application does not affect application performance.
- **Traffic splitting:** Support multiple versions of your functions, split traffic between different versions and roll your function back to a prior version.

## Objectives

In this lab, you:

- Write a function that responds to HTTP requests, and deploy the function using Google Cloud console.
- Write a function that responds to Cloud Storage events, and deploy the function from your local Cloud Shell environment.
- Write unit tests for your function and test your function locally.
- Deploy multiple revisions of a Cloud Run function using the Google Cloud console.
- Test the latest revision of your function and verify it works as expected.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `4109b333d4e98af5` | Provenance: `extracted_page`

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `4529b1c2e3f3476b` | Provenance: `extracted_page`

[core]
project =

**Example output:**

[core]
project = qwiklabs-gcp-44776a13dea667a6
**Note:** 
Full documentation of **gcloud** is available in the
[gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Enable APIs

Before you create Cloud Run functions, you must enable the relevant APIs.

1. Sign in to the Google Cloud console with your lab credentials, and open the Cloud Shell terminal window.
2. Run the following commands in Cloud Shell to set your Project ID and Region environment variables:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|set at lab start}}}
3. Run the following command to enable all necessary service APIs.

gcloud services enable \
   artifactregistry.googleapis.com \
   cloudfunctions.googleapis.com \
   cloudbuild.googleapis.com \
   eventarc.googleapis.com \
   run.googleapis.com \
   logging.googleapis.com \
   storage.googleapis.com \
   pubsub.googleapis.com
4. If prompted, click **Authorize**.

## Task 2. Create an HTTP function

For the first function, you create an authenticated Node.js function that responds to HTTP requests to convert a temperature value from Fahrenheit to Celsius, and respond with the converted temperature value.

### Create the function

1. To access Cloud Run functions, on the **Navigation menu** (), click **Cloud Run > Services**.

**Note:** If Cloud Run is not listed in the navigation menu, click View All Products. Scroll to the section on Serverless, click the favorite next to Cloud Run, and then click Cloud Run.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `1dacf1003deaea10` | Provenance: `extracted_page`

You are redirected to **Cloud Run** in the console.
2. Click **Write a Function**.
3. For **Service name**, type `temperature-converter`.
4. For **Region**, select the  region.
5. For **Runtine**, select the latest version of the Node.js language runtime.
6. For **Authentication**, select **Require authentication**.
7. Scroll to the bottom and expand **Containers, Networking, Security**.
8. For **Revision scaling**, for **Maximum number of instances**, enter 1.
9. Leave the remaining settings as their defaults, and click **Create**.
10. For **Function entry point**, type `convertTemp`.
11. In the Inline Editor, replace any existing sample code with the following code in the `index.js` file:

const functions = require('@google-cloud/functions-framework');
    functions.http('convertTemp', (req, res) => {
    var dirn = req.query.convert;
    var ctemp = (req.query.temp - 32) \* 5/9;
    var target\_unit = 'Celsius';
    if (req.query.temp === undefined) {
    res.status(400);
    res.send('Temperature value not supplied in request.');
    }
    if (dirn === undefined)
    dirn = process.env.TEMP\_CONVERT\_TO;
    if (dirn === 'ctof') {
    ctemp = (req.query.temp \* 9/5) + 32;
    target\_unit = 'Fahrenheit';
    }
    res.send(`Temperature in ${target\_unit} is: ${ctemp.toFixed(2)}.`);
    });

This is a simple HTTP function in Node.js that converts a temperature value in Fahrenheit or Celsius passed in the request and responds with the converted value.
12. In the Inline Editor, replace any existing sample code with the following code in the `package.json` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `29366cf43421df54` | Provenance: `extracted_page`

{
    "name": "temperature-converter",
    "version": "1.0.0",
    "dependencies": {
    "@google-cloud/functions-framework": "^3.0.0"
    }
    }
    Functions framework is an open source FaaS (function as a service) framework and library that lets you write lightweight functions that run in different environments that include Cloud Run functions, your local development machine, and Cloud Run.

For more information, view the [functions framework documentation](https://cloud.google.com/functions/docs/functions-framework).

### Deploy and test the function

1. To deploy the function, click **Save and redeploy**. Wait until the Cloud Build and underlying Cloud Run service is created.

After the function is deployed, a green check mark is displayed next to the function name in the Cloud Run Services page.
2. In Cloud Shell, retrieve the HTTP URI of the function and store it in an environment variable:

FUNCTION\_URI=$(gcloud run services describe temperature-converter --region $REGION --format 'value(status.url)'); echo $FUNCTION\_URI
3. In Cloud Shell, test the function with the following command:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?temp=70"

You should see the following message as a response:

Temperature in Celsius is: 21.11.
4. Rerun the command passing in the temperature value in Celsius and the conversion unit:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?temp=21.11&convert=ctof"

You should see the following message as a response:

Temperature in Fahrenheit is: 70.00.

Click **Check my progress** to verify the objective.
Create an HTTP function

## Task 3. Create a Cloud Storage function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `2c999722aeca8699` | Provenance: `extracted_page`

In this task, you create an event-driven function in Node.js that responds to events from a Cloud Storage bucket.

### Setup

To use Cloud Storage triggers with Cloud Run functions, the Cloud Storage service agent must have the Pub/Sub Publisher (`roles/pubsub.publisher`) IAM role on your project.

Cloud Storage functions are based on Pub/Sub notifications from Cloud Storage, and support the `finalize`, `delete`, `archive`, and `metadata update` event types.

1. In Cloud Shell, run the following command to set the PROJECT\_NUMBER variable:

export PROJECT\_NUMBER=$(gcloud projects describe $PROJECT\_ID --format='value(projectNumber)')
2. Run the following command to grant the default Compute Engine service account within your project the necessary permissions to receive events from Eventarc:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com" \
   --role="roles/eventarc.eventReceiver"
3. Run the following commands to retrieve the Cloud Storage service agent for your project, and grant it the permission to publish messages to Pub/Sub topics:

gcloud beta services identity create --service=storage.googleapis.com --project=$PROJECT\_ID
   gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role='roles/pubsub.publisher'
4. To trigger the function in a later task, you will upload a file to Cloud Storage. Copy this file that contains sample temperature data to your Cloud Shell environment:

gcloud storage cp gs://cloud-training/CBL491/data/average-temps.csv .

### Create the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `abfb25fd1dbbc848` | Provenance: `extracted_page`

1. In this subtask, you develop a function locally in Cloud Shell. Create a directory and navigate to it:

mkdir ~/temp-data-checker && cd $\_
2. Create the `index.js` and `package.json` files for your Node.js function:

touch index.js && touch package.json
3. In the Cloud Shell toolbar, click **Open Editor**.

You can switch between Cloud Shell and the code editor using **Open Editor** and **Open Terminal**, or click **Open in new window** to leave the editor open in a separate tab.
4. In the editor **Explorer**, expand the `temp-data-checker` folder.
5. Add the following code to the `temp-data-checker/index.js` file:

const functions = require('@google-cloud/functions-framework');
   // Register a CloudEvent callback with the Functions Framework that will
   // be triggered by Cloud Storage events.
   functions.cloudEvent('checkTempData', cloudEvent => {
   console.log(`Event ID: ${cloudEvent.id}`);
   console.log(`Event Type: ${cloudEvent.type}`);
   const file = cloudEvent.data;
   console.log(`Bucket: ${file.bucket}`);
   console.log(`File: ${file.name}`);
   console.log(`Created: ${file.timeCreated}`);
   });
   The function uses `console.log` statements to log messages to stdout. Cloud Run functions includes simple runtime logging by default. Log messages are picked up and parsed by Cloud Run functions and sent to Cloud Logging, where they can be viewed in the Cloud console.
6. To specify dependencies and other package information for your Node.js function, add the following content to the `temp-data-checker/package.json` file:

{
   "name": "temperature-data-checker",
   "version": "0.0.1",
   "main": "index.js",
   "dependencies": {
   "@google-cloud/functions-framework": "^2.1.0"
   }
   }

### Deploy the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `8ff443a3fc7694ca` | Provenance: `extracted_page`

1. Return to the Cloud Shell terminal window, and then set an environment variable for the bucket name:

BUCKET="gs://gcf-temperature-data-$PROJECT\_ID"
2. Create a Cloud Storage bucket to store our temperature data file:

gcloud storage buckets create -l $REGION $BUCKET
3. Granted the required role to the Eventarc service agent:

gcloud projects add-iam-policy-binding $PROJECT\_ID \
   --member="serviceAccount:service-$PROJECT\_NUMBER@gs-project-accounts.iam.gserviceaccount.com" \
   --role="roles/eventarc.serviceAgent"
4. To deploy the function, execute the following command in Cloud Shell:

gcloud functions deploy temperature-data-checker \
   --gen2 \
   --runtime {{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --entry-point checkTempData \
   --source . \
   --region $REGION \
   --trigger-bucket $BUCKET \
   --trigger-location $REGION \
   --max-instances 1

By specifying the `trigger-bucket`, every change to the files in this bucket will trigger function execution.

**Note:** If you see a permissions error, please wait a few minutes, and try the deployment again. It takes some time for the APIs to be enabled.
5. Verify that the function was deployed successfully.

### Test the function

1. Test the function by uploading the temperature data file to the Cloud Storage bucket:

gcloud storage cp ~/average-temps.csv $BUCKET/average-temps.csv
2. Run the following command. You should see information from the received CloudEvent in the logs:

gcloud functions logs read temperature-data-checker \
   --region $REGION --gen2 --limit=100 --format "value(log)"
   **Note:** It may take a minute for the logs to generate.

You should see output similar to the following:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `b3232df14202a791` | Provenance: `extracted_page`

Created: 2024-08-28T13:18:34.980Z
   File: average-temps.csv
   Bucket: gcf-temperature-data-cf-project
   Event Type: google.cloud.storage.object.v1.finalized
   Event ID: 5834307012388233
   The Cloud Storage function created in this lab extracts metadata about the bucket and resource that was created. To extract and process the data with downstream services, use the [Cloud Storage client libraries](https://cloud.google.com/storage/docs/reference/libraries) for your language runtime.

Click **Check my progress** to verify the objective.
Create a Cloud Storage function

## Task 4. Local development and testing

Cloud Run functions supports several methods of running your functions outside of Cloud Run functions itself. This is useful during iterative development, pre-deployment testing in local environments, data locality compliance, and multi-cloud deployments.

In this task, you modify an existing HTTP function, develop unit and integration tests, and test the function locally before deploying the function to Cloud Run functions.

### Download the function source code

1. To access Cloud Run functions, in the **Navigation menu** (), click **Cloud Run > Overview**.
2. To view the details of the **temperature-converter** function, select it's name.
3. To view the function source code, click the **SOURCE** tab.
4. Click **Download archive**, and save the zip file in a folder on your computer renaming it to `function-source.zip`.
5. In the Cloud Shell toolbar, click the **More** menu (), and select **Upload**.
6. In the **Upload** dialog, click **Choose Files**.
7. Select the zip file from the folder that you downloaded previously, click **Open**, and then click **Upload** in the dialog.
8. After the file is uploaded, in Cloud Shell, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `c53c96f2dd12bfce` | Provenance: `extracted_page`

mkdir ~/temp-data-converter && cd $\_
9. Extract the contents of the .zip file:

unzip ../function-source.zip

### Add unit tests to the function code

Let's first add some unit tests to the temperature-convert function.

1. Create a directory that will contain all the function tests, and the unit test source file:

mkdir tests && touch tests/unit.http.test.js
2. In the Cloud Shell toolbar, click **Open Editor**.
3. In the editor, add the following code to the `temp-data-converter/tests/unit.http.test.js` file. The test code creates a mock that wraps HTTP requests and responses and uses Sinon stubs to interpret the responses received from the function.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `b937f1f5b242d7cc` | Provenance: `extracted_page`

const {getFunction} = require('@google-cloud/functions-framework/testing');
   describe('functions\_convert\_temperature\_http', () => {
   // Sinon is a testing framework that is used to create mocks for Node.js applications written in Express.
   // Express is Node.js web application framework used to implement HTTP functions.
   const sinon = require('sinon');
   const assert = require('assert');
   require('../');
   const getMocks = () => {
   const req = {body: {}, query: {}};
   return {
   req: req,
   res: {
   send: sinon.stub().returnsThis(),
   status: sinon.stub().returnsThis()
   },
   };
   };
   let envOrig;
   before(() => {
   envOrig = JSON.stringify(process.env);
   });
   after(() => {
   process.env = JSON.parse(envOrig);
   });
   it('convertTemp: should convert a Fahrenheit temp value by default', () => {
   const mocks = getMocks();
   mocks.req.query = {temp: 70};
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.send.calledOnceWith('Temperature in Celsius is: 21.11.'), true);
   });
   it('convertTemp: should convert a Celsius temp value', () => {
   const mocks = getMocks();
   mocks.req.query = {temp: 21.11, convert: 'ctof'};
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.send.calledOnceWith('Temperature in Fahrenheit is: 70.00.'), true);
   });
   it('convertTemp: should convert a Celsius temp value by default', () => {
   process.env.TEMP\_CONVERT\_TO = 'ctof';
   const mocks = getMocks();
   mocks.req.query = {temp: 21.11};
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.send.calledOnceWith('Temperature in Fahrenheit is:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `4bd09974d022df4e` | Provenance: `extracted_page`

70.00.'), true);
   });
   it('convertTemp: should return an error message', () => {
   const mocks = getMocks();
   const convertTemp = getFunction('convertTemp');
   convertTemp(mocks.req, mocks.res);
   assert.strictEqual(mocks.res.status.calledOnce, true);
   assert.strictEqual(mocks.res.status.firstCall.args[0], 400);
   });
   });
   **Note:** We have four unit tests, of which three are positive tests that expect a certain temperature value in the response from the function.

The fourth test is a negative test that expects the function to return a response status code of 400 (Bad Request), since there is no temperature value passed in the request object.
4. In the `temp-data-converter/package.json` file, update the dependencies for your Node.js function to include the `scripts`, and `devDependencies` sections:

{
   "name": "temperature-converter",
   "version": "0.0.1",
   "main": "index.js",
   "scripts": {
   "unit-test": "mocha tests/unit\*test.js --timeout=6000 --exit",
   "test": "npm -- run unit-test"
   },
   "devDependencies": {
   "mocha": "^9.0.0",
   "sinon": "^14.0.0"
   },
   "dependencies": {
   "@google-cloud/functions-framework": "^2.1.0"
   }
   }

### Run the unit tests

1. In the Cloud Shell terminal window, run the following command to first install the function's dependencies:

npm install
   This commands runs the Node package manager that downloads any dependencies defined in the package.json file.
2. Execute the unit test:

npm test
3. From the command output, verify that all of the tests passed.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `c3df19c78ef206bc` | Provenance: `extracted_page`

> temperature-converter@0.0.1 test
   > npm -- run unit-test
   > temperature-converter@0.0.1 unit-test
   > mocha tests/unit\*test.js --timeout=6000 --exit
   functions\_convert\_temperature\_http
   ✔ convertTemp: should convert a Fahrenheit temp value by default
   ✔ convertTemp: should convert a Celsius temp value
   ✔ convertTemp: should convert a Celsius temp value by default
   ✔ convertTemp: should return an error message
   4 passing (10ms)
   Mocha is a JavaScript test framework that runs on Node.js an enables asynchronous testing in a simple, flexible manner.
   You should also consider implementing unit, integration, and system tests for your HTTP and event-driven Cloud Run functions. To learn more about implementing pre-deployment testing, see the links in the **Learn More** section at the end of this lab.

## Task 5. Create function revisions

Cloud Run functions supports multiple revisions of a function, enabling you to split traffic between different revisions or roll your function back to a prior revision.

Each time you deploy or redeploy a function, a new revision of the underlying Cloud Run service is automatically created. Revisions are immutable and cannot be modified once they are created. To make changes to a function, you must redeploy it.

In this task, you deploy the HTTP function that you created in the previous task with an environment variable, and use the Google Cloud console to manage traffic between two revisions of the function.

### Redeploy the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `afd7ba4a1e1bac6c` | Provenance: `extracted_page`

1. In the Google Cloud console, navigate to the **Function details** page of the `temperature-converter` function.
2. Click **Edit and deploy new revision**.
3. In the **Container** tab, select the **Variables and secrets** tab.
4. To add an environment variable, in the **Environment variables** section, click **Add Variable**.
5. For **Name 1**, type **TEMP\_CONVERT\_TO**
6. To provide a value for the environment variable, for **Value 1**, type **ctof**
7. Click **Deploy**.
8. Wait for the deploy process to complete. After the process is completed, you will have two revisions of the function displayed.

By default, the latest deployed revision receives 100% of traffic to the function. This revision is deployed with an environment variable that instructs the function to convert all temperature values from Celsius to Fahrenheit by default.

### Test the latest function revision

1. In Cloud Shell, to test the function, run the following `curl` command with the `temp` query parameter value in Celsius:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?temp=21.11"

You should see the following response message from the function:

Temperature in Fahrenheit is: 70.00.

Click **Check my progress** to verify the objective.
Create function revisions

## Congratulations!

In this lab, you deployed Cloud Run functions that responded to HTTP requests and Cloud Storage Events. You implemented pre-deployment testing with unit tests for an HTTP function and executed them to verify positive and negative scenarios when calling the function. You also deployed multiple revisions of a function and tested the latest revision to verify the function behavior.

### Next Steps / Learn More

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621681
ID: `4b90916187da6267` | Provenance: `extracted_page`

For more information about Cloud Run functions, view the documentation:

- [Cloud Run functions](https://cloud.google.com/functions)
- [Testing Cloud Run functions](https://cloud.google.com/functions/docs/testing/test-overview)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `821e625c7368e6a3` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687

#### Checkpoints

Set up a Memorystore for Redis instance

Check my progress

/ 20

Set up Serverless VPC Access

Check my progress

/ 20

Create an event-driven function for PubSub

Check my progress

/ 20

Create an HTTP function

Check my progress

/ 20

Connect to a VM instance from an HTTP function

Check my progress

/ 20

Set up a Memorystore for Redis instance

Check my progress

/ 20

Set up Serverless VPC Access

Check my progress

/ 20

Create an event-driven function for PubSub

Check my progress

/ 20

Create an HTTP function

Check my progress

/ 20

Connect to a VM instance from an HTTP function

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Cloud Run functions let you connect directly to your VPC network enabling your functions to access Compute Engine VM instances, Memorystore instances, and other resources with an internal IP address.

In this lab, you will use Serverless VPC Access to connect a Cloud Run function to your VPC network and access data in a Memorystore instance running in your network.
You will also use the connector to access a web server running on a VM instance in your network.

## Objectives

In this lab, you will:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `0145bde2cd992579` | Provenance: `extracted_page`

- Set up a Memorystore for Redis instance.
- Create a Serverless VPC Access Connector to enable Serverless VPC Access.
- Write a Pub/Sub event-driven function that uses the connector to store the message content in the Redis database.
- Write an HTTP function to fetch data from the Redis database using the connector, and return the message data in an HTTP response.
- Write an HTTP function to access a web server running on a VM instance in your VPC network.

Here's a high-level overview of the resources that you create in this lab:

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `65b18cc601812c00` | Provenance: `extracted_page`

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

## Task 1. Enable APIs

Before you create Cloud Run functions, you must enable the relevant APIs.

1. To set your `Project ID` and `Region` environment variables, activate Cloud Shell, and then run the following commands:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|set at lab start}}}
2. Run the following command to enable all necessary services:

gcloud services enable \
   artifactregistry.googleapis.com \
   cloudfunctions.googleapis.com \
   cloudbuild.googleapis.com \
   eventarc.googleapis.com \
   run.googleapis.com \
   logging.googleapis.com \
   pubsub.googleapis.com \
   redis.googleapis.com \
   vpcaccess.googleapis.com

## Task 2. Set up a Memorystore for Redis instance

Memorystore is a Google Cloud service that provides a fully managed, highly available, scalable, and secure in-memory cache solution for Redis and Memcached.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `4c3fc90c406894c7` | Provenance: `extracted_page`

In this task, you set up a Memorystore for Redis instance in your Google Cloud project. This instance is used by the Cloud Run function to store data which you will develop in a later task of the lab.

### Create the Memorystore instance

1. Set an environment variable for the Memorystore instance name:

REDIS\_INSTANCE=customerdb
2. To create a 2GiB Memorystore for Redis instance, run the following command:

gcloud redis instances create $REDIS\_INSTANCE \
   --size=2 --region=$REGION \
   --redis-version=redis\_6\_x
   It will take a few minutes to create the Memorystore for Redis instance. You can proceed and complete Task 3 to set up Serverless VPC Access, and then return to complete the remaining steps in this task after the Redis instance is created.
3. To view the instance details after it is successfully created, run the following command:

gcloud redis instances describe $REDIS\_INSTANCE --region=$REGION

### Create environment variables

1. Save the host IP address of Memorystore instance in an environment variable

REDIS\_IP=$(gcloud redis instances describe $REDIS\_INSTANCE --region=$REGION --format="value(host)"); echo $REDIS\_IP
2. Save the port of the Memorystore instance in an environment variable:

REDIS\_PORT=$(gcloud redis instances describe $REDIS\_INSTANCE --region=$REGION --format="value(port)"); echo $REDIS\_PORT
   You'll use the host and port values in a subsequent task to connect to the instance.

Click **Check my progress** to verify the objective.
Set up a Memorystore for Redis instance

## Task 3. Set up Serverless VPC Access

To send requests from Cloud Run functions to resources in your VPC network and receive the corresponding responses without using the public internet, you must set up Serverless VPC Access.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `3d232f6ce9f90ab5` | Provenance: `extracted_page`

### Set up a Serverless VPC Access connector

1. In the Google Cloud console **Navigation menu** (), under **Networking**, click **VPC network**, and then select **Serverless VPC access**.
2. To create a Serverless VPC Access connector, click **Create Connector**.
3. For the connector **Name**, type **test-connector**
4. For **Region**, select
5. For **Subnet**, select **Custom IP range**.
6. For the **IP range**, type **10.8.0.0**

**Note:** The IP range must be an unreserved internal /28 subnet specified in CIDR notation. This IP range must not overlap with any existing IP address reservations in your VPC network. This IP address range is used when scaling to create additional connector instances.

The Region specified for the connector must be the same region where your Cloud Run functions are hosted.
7. Leave the other settings as their defaults, and Click **Create**.

A green check mark will appear next to the connector's name when it's ready to use.
8. To verify the connector details, in Cloud Shell, run the following command:

gcloud compute networks vpc-access connectors \
   describe test-connector \
   --region $REGION

Click **Check my progress** to verify the objective.
Set up Serverless VPC Access

If you skipped ahead to complete this task while the Redis instance is being created, go back to complete the remaining steps in Task 2.

## Task 4. Create an event-driven function for Pub/Sub

Now that the Serverless VPC Access connector is created, you can develop a Cloud Run function to access data in the Memorystore Redis instance using the connector.

In this task, you create a Pub/Sub event-driven function in Python to store and fetch data to and from the Memorystore instance.

### Create a Pub/Sub topic

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `0f0bda1d77f56f18` | Provenance: `extracted_page`

1. You must first create a topic that the function will listen for messages. Set an environment variable for the topic name:

TOPIC=add\_redis
2. To create a topic, run the following command:

gcloud pubsub topics create $TOPIC

### Write the function code

1. Run the following command to create the folder and files for the function and navigate to the folder:

mkdir ~/redis-pubsub && cd $\_
   touch main.py && touch requirements.txt
2. Click the **Open Editor** button on the toolbar of Cloud Shell. (You can switch between Cloud Shell and the code editor by using the **Open Editor** and **Open Terminal** icons as required).
3. In the Cloud Shell Editor, select the `redis-pubsub` folder.
4. In the Editor, add the following code to the `redis-pubsub/main.py` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `15bbf826ada29f58` | Provenance: `extracted_page`

import os
   import base64
   import json
   import redis
   import functions\_framework
   redis\_host = os.environ.get('REDISHOST', 'localhost')
   redis\_port = int(os.environ.get('REDISPORT', 6379))
   redis\_client = redis.StrictRedis(host=redis\_host, port=redis\_port)
   # Triggered from a message on a Pub/Sub topic.
   @functions\_framework.cloud\_event
   def addToRedis(cloud\_event):
   # The Pub/Sub message data is stored as a base64-encoded string in the cloud\_event.data property
   # The expected value should be a JSON string.
   json\_data\_str = base64.b64decode(cloud\_event.data["message"]["data"]).decode()
   json\_payload = json.loads(json\_data\_str)
   response\_data = ""
   if json\_payload and 'id' in json\_payload:
   id = json\_payload['id']
   data = redis\_client.set(id, json\_data\_str)
   response\_data = redis\_client.get(id)
   print(f"Added data to Redis: {response\_data}")
   else:
   print("Message is invalid, or missing an 'id' attribute")
5. To specify the function code dependencies, add the following content to the `redis-pubsub/requirements.txt` file.

functions-framework==3.2.0
   redis==4.3.4

### Deploy and test the Cloud Run function

1. To deploy the Cloud Run function, in Cloud Shell, run the following command:

gcloud functions deploy python-pubsub-function \
   --runtime=python313 \
   --region=$REGION \
   --source=. \
   --entry-point=addToRedis \
   --trigger-topic=$TOPIC \
   --vpc-connector projects/$PROJECT\_ID/locations/$REGION/connectors/test-connector \
   --set-env-vars REDISHOST=$REDIS\_IP,REDISPORT=$REDIS\_PORT
2. For the pop-up **Bind the role to service account** enter `n`.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `fcefb06524d47231` | Provenance: `extracted_page`

The Cloud Run function is deployed with a Pub/Sub trigger topic, the Serverless VPC Access connector, and environment variables that provide the function with the host IP address and port of the Memorystore Redis instance.
   **Note:** If you see a permissions error, please wait a few minutes, and try the deployment again.
3. To test the function, publish a message to the topic:

gcloud pubsub topics publish $TOPIC --message='{"id": 1234, "firstName": "Lucas" ,"lastName": "Sherman", "Phone": "555-555-5555"}'

### View the function logs

1. In Google Cloud console, navigate to the Cloud Run functions overview page, and click the `python-pubsub-function` name.
2. Click **Logs**.
3. Verify the log entry that indicates that the JSON data payload sent in the Pub/Sub message is added to Redis.

Click **Check my progress** to verify the objective.
Create an event-driven function for Pub/Sub

## Task 5. Create an HTTP function

In this task, you create an HTTP function in Python to query the Memorystore for Redis instance and return data based on an identifier that is passed in the request.

### Write the function code

1. Run the following command to create a folder and files for the HTTP function and navigate to the folder:

mkdir ~/redis-http && cd $\_
   touch main.py && touch requirements.txt
2. In the Cloud Shell toolbar, click **Open Editor**.
3. In the Cloud Shell Editor, select the `redis-http` folder.
4. In the editor, add the following code to the `redis-http/main.py` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `9a6c6fc60830f240` | Provenance: `extracted_page`

import os
   import redis
   from flask import request
   import functions\_framework
   redis\_host = os.environ.get('REDISHOST', 'localhost')
   redis\_port = int(os.environ.get('REDISPORT', 6379))
   redis\_client = redis.StrictRedis(host=redis\_host, port=redis\_port)
   @functions\_framework.http
   def getFromRedis(request):
   response\_data = ""
   if request.method == 'GET':
   id = request.args.get('id')
   try:
   response\_data = redis\_client.get(id)
   except RuntimeError:
   response\_data = ""
   if response\_data is None:
   response\_data = ""
   return response\_data
5. To specify the function code dependencies, add the following lines to the `redis-http/requirements.txt` file:

functions-framework==3.2.0
   redis==4.3.4
   It's a good idea to separate your function's dependencies for each function so that only modules needed for your function are loaded at function instance startup time. This reduces function latency during cold starts.

### Deploy and test the Cloud Run function

1. To deploy the Cloud Run function, in Cloud Shell, run the following command:

gcloud functions deploy http-get-redis \
   --gen2 \
   --runtime python313 \
   --entry-point getFromRedis \
   --source . \
   --region $REGION \
   --trigger-http \
   --timeout 600s \
   --max-instances 1 \
   --vpc-connector projects/$PROJECT\_ID/locations/$REGION/connectors/test-connector \
   --set-env-vars REDISHOST=$REDIS\_IP,REDISPORT=$REDIS\_PORT \
   --no-allow-unauthenticated
   **Note:** If you see a permissions error, please wait a few minutes, and try the deployment again.
2. After the function is deployed, retrieve the HTTP URI of the function and store it in an environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `f68d78ab5b7b23e8` | Provenance: `extracted_page`

FUNCTION\_URI=$(gcloud functions describe http-get-redis --gen2 --region $REGION --format "value(serviceConfig.uri)"); echo $FUNCTION\_URI
3. To test the function, run the following `curl` command:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?id=1234"
   **Note:** Pass the same *id* parameter value that was used when testing the Pub/Sub function trigger in the previous task.
4. Verify that the response from the HTTP function matches the JSON data that was previously stored in the Redis instance:

{"id": 1234, "firstName": "Lucas" ,"lastName": "Sherman", "Phone": "555-555-5555"}

Click **Check my progress** to verify the objective.
Create an HTTP function

## Task 6. Connect to a VM instance from an HTTP function

Connecting to resources in your VPC network from Cloud Run functions requires the use of a Serverless VPC Access connector.
In this task, you create a VM, and an HTTP function to connect to the VM instance.

### Create a VM startup script

1. Before creating a VM, in Cloud Shell, download a startup script that installs and runs a simple web server:

gcloud storage cp gs://cloud-training/CBL492/startup.sh .
2. To view the contents of the VM startup script, run:

cat startup.sh

### Create a VM

1. Set an environment variable for the zone in which the VM will be created:

ZONE={{{project\_0.default\_zone|set at lab start}}}
2. To create a VM with the startup script, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `adad6889ff0aa8c2` | Provenance: `extracted_page`

gcloud compute instances create webserver-vm \
   --image-project={{{project\_0.startup\_script.debian\_image\_project | debian\_image\_project}}} \
   --image-family={{{project\_0.startup\_script.debian\_image\_id\_short | debian\_image\_id\_short}}} \
   --metadata-from-file=startup-script=./startup.sh \
   --machine-type e2-standard-2 \
   --tags=http-server \
   --scopes=https://www.googleapis.com/auth/cloud-platform \
   --zone $ZONE
3. Add a firewall rule to the VPC network to enable HTTP traffic to reach the VM:

gcloud compute --project=$PROJECT\_ID \
   firewall-rules create default-allow-http \
   --direction=INGRESS \
   --priority=1000 \
   --network=default \
   --action=ALLOW \
   --rules=tcp:80 \
   --source-ranges=0.0.0.0/0 \
   --target-tags=http-server
4. To verify that the VM is created and running, in Google Cloud console, navigate to **Compute Engine**, and click **VM instances**.

There should be one VM listed with a green check to indicate that it is running:
5. Save the internal and external IP addresses of the VM in environment variables. These variables will be used later when testing the function.

VM\_INT\_IP=$(gcloud compute instances describe webserver-vm --format='get(networkInterfaces[0].networkIP)' --zone $ZONE); echo $VM\_INT\_IP

VM\_EXT\_IP=$(gcloud compute instances describe webserver-vm --format='get(networkInterfaces[0].accessConfigs[0].natIP)' --zone $ZONE); echo $VM\_EXT\_IP

### Write the function code

In this subtask, you write the HTTP function which when triggered connects to the VM that you created.

1. Run the following command to create a folder and files for the HTTP function code and navigate to the folder:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `d9ee49606f66a0c9` | Provenance: `extracted_page`

mkdir ~/vm-http && cd $\_
   touch main.py && touch requirements.txt
2. In the Cloud Shell toolbar, click **Open Editor**.
3. In the Cloud Shell Editor, select the `vm-http` folder.
4. In the editor, add the following code to the `vm-http/main.py` file:

import functions\_framework
   import requests
   @functions\_framework.http
   def connectVM(request):
   resp\_text = ""
   if request.method == 'GET':
   ip = request.args.get('ip')
   try:
   response\_data = requests.get(f"http://{ip}")
   resp\_text = response\_data.text
   except RuntimeError:
   print ("Error while connecting to VM")
   return resp\_text
   The function makes a GET HTTP request to the web server running on the VM. The web server's endpoint IP address is passed to the function as a query parameter in the function URL.
5. In the editor, add the following to the `vm-http/requirements.txt` file:

functions-framework==3.2.0
   Werkzeug==2.3.7
   flask==2.1.3
   requests==2.28.1

### Deploy the Cloud Run function

1. To deploy the Cloud Run function, in Cloud Shell, run the following command:

gcloud functions deploy vm-connector \
   --runtime python313 \
   --entry-point connectVM \
   --source . \
   --region $REGION \
   --trigger-http \
   --timeout 10s \
   --max-instances 1 \
   --no-allow-unauthenticated
2. After the function is deployed successfully, to extract the function's URL, run the following command:

FUNCTION\_URI=$(gcloud functions describe vm-connector --region $REGION --format='value(url)'); echo $FUNCTION\_URI

### Test the Cloud Run function

1. Test the function by providing the VM's external IP address in the function URL:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?ip=$VM\_EXT\_IP"

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `4bd07bb6a4f591ec` | Provenance: `extracted_page`

The command should return the HTML response from the web server running on the VM:

<html><body><p>Linux startup script from a local file.</p></body></html>
   By default, Cloud Run functions can access public external IPs or URLs. You can change this behavior by modifying the function's egress settings to route traffic from your function through your VPC network using a connector.
2. Repeat the test, providing the VM's internal IP address to the function URL:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?ip=$VM\_INT\_IP"

The function times out after approximately 10 seconds since by default your function cannot access the VM on its internal IP address.

An error is reported:

upstream request timeout

### Use the VPC connector

To access the VM or other internal resources in your VPC network from your Cloud Run function, you must use a Serverless VPC Access connector.

1. Re-enable the Cloud Function API:

gcloud services disable cloudfunctions.googleapis.com

gcloud services enable cloudfunctions.googleapis.com
2. Redeploy the HTTP function setting the VPC connector that you created earlier in this lab:

gcloud functions deploy vm-connector \
   --runtime python313\
   --entry-point connectVM \
   --source . \
   --region $REGION \
   --trigger-http \
   --timeout 10s \
   --max-instances 1 \
   --no-allow-unauthenticated \
   --vpc-connector projects/$PROJECT\_ID/locations/$REGION/connectors/test-connector
   **Note:** If you see a permissions error, please wait a few minutes, and try the deployment again.
3. After the function is redeployed, test the internal connection to the VM:

curl -H "Authorization: bearer $(gcloud auth print-identity-token)" "${FUNCTION\_URI}?ip=$VM\_INT\_IP"

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621687
ID: `9f110c971a81775f` | Provenance: `extracted_page`

The function now returns the HTML response from the web server running on the VM:

<html><body><p>Linux startup script from a local file.</p></body></html>

Click **Check my progress** to verify the objective.
Connect to a VM instance from an HTTP function

## Congratulations!

In this lab, you created a Memorystore for Redis instance and set up Serverless VPC Access to connect Cloud Run functions to the instance in your VPC network. You then created a Pub/Sub event-driven function to connect to the Redis instance and store the contents of the message. You also created an HTTP function to connect to the Redis instance and fetch the data from the instance based on an identifier passed in the request to the function. Finally, you created a VM and used a Serverless VPC Access connector to connect an HTTP function to the VM through its internal IP address.

### Next Steps / Learn More

For more information about Memorystore, view the documentation:

- [Memorystore](https://cloud.google.com/memorystore)

For more information on Serverless VPC Access view the documentation:

- [Reading - Configuring Serverless VPC Access](https://storage.googleapis.com/cloud-training/T-DVFUNC-I/v1.0.0/readings/Configuring%20Serverless%20VPC%20Access%20for%20Cloud%20Functions%20_%20Reading.pdf)
- [Serverless VPC Access](https://cloud.google.com/vpc/docs/serverless-vpc-access)

**Lab Last Tested November 11, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `df297bf0d54895a7` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697

#### Checkpoints

Set up Firestore

Check my progress

/ 20

Develop an event-driven function for new Firestore documents

Check my progress

/ 20

Develop an event-driven function for Firestore to update a document

Check my progress

/ 30

Use Secrets with Cloud Run functions

Check my progress

/ 30

Set up Firestore

Check my progress

/ 20

Develop an event-driven function for new Firestore documents

Check my progress

/ 20

Develop an event-driven function for Firestore to update a document

Check my progress

/ 30

Use Secrets with Cloud Run functions

Check my progress

/ 30

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Cloud Run functions can extend your applications and services by integrating with Google Cloud databases namely Firestore, Cloud Spanner, Cloud SQL, Cloud Bigtable and with Memorystore, Google Cloud's in-memory datastore cache service.

In this lab, you create Cloud Run functions that integrate with Firestore, Google Cloud's serverless NoSQL document database. You'll use the Cloud Run functions Framework and Firestore client library for Node.js to create functions, and set up triggers to execute them when events occur in the database.

A Firestore function's lifecycle typically involves these steps:

- Wait for changes to a particular document in the Firestore database.
- Trigger when an event occurs.
- Perform tasks using a data object that is received with a snapshot of the affected document.

## Objectives

In this lab, you will:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `7c0ce210d6f49076` | Provenance: `extracted_page`

- Set up a Firestore database.
- Develop and deploy an event-driven function to log information when a document is created in Firestore.
- Develop and deploy an event-driven function to update the document contents.
- Access and use Secrets with Cloud Run functions.
- Use the Google Cloud console to view logs generated by your function.

## Setup

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

**Note:** If you already have your own personal Google Cloud account or project, do not use it for this lab.
**Note:** If you are using a Pixelbook, open an Incognito window to run this lab.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `35d22d692ae1b9fa` | Provenance: `extracted_page`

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

## Task 1. Set up the environment

In this task, you set up environment variables and enable relevant service APIs that are needed to perform this lab.

### Set environment variables

Before you create Cloud Run functions, you set some environment variables.

1. Sign in to the Google Cloud console with your lab credentials, and open the Cloud Shell terminal window.
2. Run the following command in Cloud Shell to set your Project ID and REGION environment variables.

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|set at lab start}}}
3. Set an environment variable for the Project Number:

PROJECT\_NUMBER=$(gcloud projects describe "$PROJECT\_ID" \
   --format="value(projectNumber)")
4. Set the default region for Cloud Run functions:

gcloud config set functions/region {{{project\_0.default\_region|set at lab start}}}

### Enable APIs

1. To enable service APIs that are needed for this lab, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `64495564ce7a2f89` | Provenance: `extracted_page`

gcloud services enable \
   artifactregistry.googleapis.com \
   cloudfunctions.googleapis.com \
   cloudbuild.googleapis.com \
   eventarc.googleapis.com \
   run.googleapis.com \
   logging.googleapis.com \
   storage.googleapis.com \
   pubsub.googleapis.com

## Task 2. Set up Firestore

To perform the tasks in this lab, you need to set up a Firestore database. Firestore stores data in the form of documents and collections. To use Cloud Run functions with Firestore, you must first set up Firestore before deploying the functions.

1. In the Google Cloud Console, click the Search bar in the top navigation and type **Firestore**. Select **Firestore** from the search results.
2. Click **Create a Firestore database**.
3. Select **Standard Edition**.
4. For Security rules, choose **Open**.
5. In Location type, click **Region**, and then select the lab region set at lab start from the list.

**Note:** If the list of regions is not populated, refresh the browser or try the wizard again from the Cloud console menu.
6. Leave the other settings as their defaults, and click **Create Database**.

Click **Check my progress** to verify the objective.
Set up Firestore.

## Task 3. Develop an event-driven function for new Firestore documents

After your Firestore database is created, you can develop your function code. In this task, you write your function's source code that responds to the creation of new documents in the database. The function logs information about the data received in the function invocation.

### Set up your working directory

Firestore functions are invoked with a `cloudevents` data structure that can be decoded using Protocol Buffers with the `protobuf.js` NPM module. For more information see the links that are provided at the end of the lab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `fed4034efe79f4e1` | Provenance: `extracted_page`

1. To copy the required `.proto` and dependency files from Cloud Storage and extract the contents from the archive, run the following command:

gcloud storage cp gs://cloud-training/CBL493/firestore\_functions.zip . && unzip firestore\_functions && rm firestore\_functions.zip
2. Change to the `firestore_functions` directory:

cd firestore\_functions

The `firestore_functions` directory also contains empty `node.js` and `package.json` files which you will update in the next subtask.

### Write the function code

1. In the Cloud Shell toolbar, click **Open Editor**.

You can switch between Cloud Shell and the code editor using **Open Editor** and **Open Terminal**, or click **Open in new window** to leave the editor open in a separate tab.
2. In the editor, add the following code to the `firestore_functions/index.js` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `f76b2e780974f124` | Provenance: `extracted_page`

/\*\*
   \* Cloud Event Function triggered by a change to a Firestore document.
   \*/
   const functions = require('@google-cloud/functions-framework');
   const protobuf = require('protobufjs');
   functions.cloudEvent('newCustomer', async cloudEvent => {
   console.log(`Function triggered by event on: ${cloudEvent.source}`);
   console.log(`Event type: ${cloudEvent.type}`);
   console.log('Loading protos...');
   const root = await protobuf.load('data.proto');
   const DocumentEventData = root.lookupType('google.events.cloud.firestore.v1.DocumentEventData');
   console.log('Decoding data...');
   const firestoreReceived = DocumentEventData.decode(cloudEvent.data);
   console.log('\nNew document:');
   console.log(JSON.stringify(firestoreReceived.value, null, 2));
   const documentData = firestoreReceived.value.fields;
   console.log('Document data:', documentData);
   });
   The code uses the functions framework Node.js library to create a function that processes data delivered using the cloudEvent specification.
3. In the editor, add the following to the `firestore_functions/package.json` file:

{
   "name": "firestore\_functions",
   "version": "0.0.1",
   "main": "index.js",
   "dependencies": {
   "@google-cloud/functions-framework": "^3.1.3",
   "protobufjs": "^7.2.2",
   "@google-cloud/firestore": "^6.0.0"
   }
   }

### Update service account permissions

Grant the Cloud Run functions service agent certain permissions before deploying the function. Run the following commands in Cloud Shell.

1. Click **Open Terminal**.
2. Set an environment variable for the Cloud Run functions service agent's service account:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `6b08ea785106e431` | Provenance: `extracted_page`

SERVICE\_ACCOUNT=service-$PROJECT\_NUMBER@gcf-admin-robot.iam.gserviceaccount.com
3. To view and get artifacts from Artifact Registry, grant the `artifactregistry.reader` role to the Cloud Run functions service account:

gcloud projects add-iam-policy-binding $PROJECT\_ID --member serviceAccount:$SERVICE\_ACCOUNT --role roles/artifactregistry.reader --condition=None
   **Note:** If you receive an error from the previous step indicating that the service account does not exist, or that the request has invalid authentication credentials, perform the following steps:
4. Disable the Cloud Functions API:

gcloud services disable cloudfunctions.googleapis.com
5. Re-enable the Cloud Functions API:

gcloud services enable cloudfunctions.googleapis.com
6. Wait a few seconds, and then rerun the command to grant the `artifactregistry.reader` role to the Cloud Run functions service account:

gcloud projects add-iam-policy-binding $PROJECT\_ID --member serviceAccount:$SERVICE\_ACCOUNT --role roles/artifactregistry.reader --condition=None

### Deploy the function

- To deploy the function, run the following command from Cloud Shell:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `b7f7b19a316a2f8b` | Provenance: `extracted_page`

gcloud functions deploy newCustomer \
  --gen2 \
  --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
  --region={{{project\_0.default\_region|set at lab start}}} \
  --trigger-location={{{project\_0.default\_region|set at lab start}}} \
  --source=. \
  --entry-point=newCustomer \
  --trigger-event-filters=type=google.cloud.firestore.document.v1.created \
  --trigger-event-filters=database='(default)' \
  --trigger-event-filters-path-pattern=document='customers/{name}'
  Firestore supports the *created*, *updated*, *deleted*, and *written* events which you specify as the *trigger-event-filter* option to the deploy command. The path pattern states that all documents in the *customers* collection should be monitored.

After the command executes successfully, the command generates the URL for the function endpoint, as shown in this sample partial command output:

...
  state: ACTIVE
  updateTime: '2024-03-19T21:38:04.917134057Z'
  url: https://{{{project\_0.default\_region|set at lab start}}}-{{{project\_0.default\_region}}}.cloudfunctions.net/newCustomer
  If you receive an error when deploying the function, wait a few minutes before retrying the deploy command. The service account permissions for Eventarc might take some time to propagate.

### Test the function

1. Navigate to **Firestore Studio** in the Cloud console.
2. To create a new document collection, click **Start collection**.
3. For **Collection ID**, type **customers**
4. To generate an ID for a document in this collection, click into **Document ID**.
5. For this document, add a field with the following values:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `1cbf824106c5bf71` | Provenance: `extracted_page`

| Field name | Field type | Field value |
   | --- | --- | --- |
   | firstname | string | Lucas |
6. Click **Save**.
7. To verify that your Cloud Run function was invoked, on the **Navigation menu** (), click **Cloud Run**.
8. Click the function name **newCustomer**.
9. Click **Logs**.
10. Verify that the log entries generated from the function code are present and display the data from the database document that you created.

You might need to click **Refresh** to view the latest log entries.

Click **Check my progress** to verify the objective.
Develop an event-driven function for new Firestore documents.

## Task 4. Develop an event-driven function for Firestore to update a document

In this task, you develop a function that is triggered when a document is updated in the Firestore database. Your function adds a new field to the document with a value that is derived from the values of some of the other document's fields.

### Write the function code

1. In the editor, add the following code below in the `firestore_functions/index.js` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `a92bda2e30f9c926` | Provenance: `extracted_page`

const Firestore = require('@google-cloud/firestore');
   const firestore = new Firestore({
   projectId: process.env.GOOGLE\_CLOUD\_PROJECT,
   });
   functions.cloudEvent('updateCustomer', async cloudEvent => {
   console.log('Loading protos...');
   const root = await protobuf.load('data.proto');
   const DocumentEventData = root.lookupType(
   'google.events.cloud.firestore.v1.DocumentEventData'
   );
   console.log('Decoding data...');
   const firestoreReceived = DocumentEventData.decode(cloudEvent.data);
   const resource = firestoreReceived.value.name;
   const affectedDoc = firestore.doc(resource.split('/documents/')[1]);
   // Fullname already exists, so don't update again to avoid infinite loop.
   if (firestoreReceived.value.fields.hasOwnProperty('fullname')) {
   console.log('Fullname is already present in document.');
   return;
   }
   if (firestoreReceived.value.fields.hasOwnProperty('lastname')) {
   const lname = firestoreReceived.value.fields.lastname.stringValue;
   const fname = firestoreReceived.value.fields.firstname.stringValue;
   const fullname = `${fname} ${lname}`
   console.log(`Adding fullname --> ${fullname}`);
   await affectedDoc.update({
   fullname: fullname
   });
   }
   });
   You can define multiple functions with their own entry points in the same project *main* file and deploy them separately to Cloud Run functions.

With this approach, every function may share the same set of dependencies even if some of those functions do not need those dependencies.

To minimize the number of dependencies needed for a particular function and reduce it's memory requirements, it is recommended to keep each function's source code in it's own top-level directory with it's own project configuration files.

### Deploy the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `e0d9b41df93f1c95` | Provenance: `extracted_page`

1. To deploy the new function, run the following command from Cloud Shell:

gcloud functions deploy updateCustomer \
   --gen2 \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --region={{{project\_0.default\_region|set at lab start}}} \
   --trigger-location={{{project\_0.default\_region|set at lab start}}} \
   --source=. \
   --entry-point=updateCustomer \
   --trigger-event-filters=type=google.cloud.firestore.document.v1.updated \
   --trigger-event-filters=database='(default)' \
   --trigger-event-filters-path-pattern=document='customers/{name}'
2. Verify the command output indicating that the function has been deployed and the state is `Active`.

### Test the function

1. In the Cloud Console, in **Firestore Studio**, select the existing documents in the `customers` collection with a `firstname` field value of **Lucas**.
2. For this document, click **Add Field**.
3. Add a field with the following values:

| Field name | Field type | Field value |
   | --- | --- | --- |
   | lastname | string | Sherman |
4. Click **Save**.
5. Wait for a few seconds, and then verify that you see a new field `fullname` is added to the document.

This indicates that your function `updateCustomer` was invoked when the document was updated.
6. To verify that your Cloud Run function was invoked, on the **Navigation menu** (), click **Cloud Run**.
7. Click the function name **updateCustomer**.
8. Click **Logs**.
9. Verify that the log entries generated from the function code are present that indicate that the `fullname` field was added to the document.

You might need to click **Refresh** to view the latest log entries.

Click **Check my progress** to verify the objective.
Develop an event-driven function for Firestore to update a document.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `7164d4b71c006048` | Provenance: `extracted_page`

## Task 5. Use Secrets with Cloud Run functions

[Secret Manager](https://cloud.google.com/secret-manager/docs) is a Google Cloud service that securely stores data like API keys, passwords, certificates, credentials, and other sensitive information. You can then access these secrets from Cloud Run functions or other services for use in your function logic or service implementation.

In this task, you create and store a credential as a secret in Secret Manager. You develop a function to access the key in your function logic.

### Create a secret

1. To create and use secrets, run the following command in Cloud Shell and enable the Secret Manager API:

gcloud services enable secretmanager.googleapis.com
2. Create and store a secret named `api-cred` with value `secret_api_key` in Secret Manager:

echo -n "secret\_api\_key" | gcloud secrets create api-cred --replication-policy="automatic" --data-file=-
   The replication-policy is used to determine which regions are used to store secrets and their versions. To specify one or more regions where a secret can be replicated, you can set the replication-policy to *user-managed*.

### Grant access

To access a secret, your function's runtime service account must be granted access to the secret.

- By default, Cloud Run functions uses the Compute Engine default service account as a function's runtime service account.

To authenticate with Secret Manager, grant the `Secret Manager Secret Accessor` role to the Compute Engine default service account:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `7bbed5d1f8fb4efe` | Provenance: `extracted_page`

gcloud secrets add-iam-policy-binding api-cred --member=serviceAccount:$PROJECT\_NUMBER-compute@developer.gserviceaccount.com --project=$PROJECT\_ID --role='roles/secretmanager.secretAccessor'
  **Note:** For production use, you should configure your function to authenticate with its own user-managed service account, that is assigned the least-permissive set of roles required to accomplish that function's tasks.

### Access the secret from your function

In this subtask, you modify the previously developed `newCustomer` function to access the secret.

- In the editor, add the following code to the `newCustomer` function in the `index.js` file. Add the code at the end of the function after the last `console.log` statement in the function body:

// BEGIN access a secret
  const fs = require('fs/promises');
  try {
  const secret = await fs.readFile('/etc/secrets/api\_cred/latest', { encoding: 'utf8' });
  // use the secret. For lab testing purposes, we log the secret.
  console.log('secret: ', secret);
  } catch (err) {
  console.log(err);
  }
  // End access a secret
  The function code reads the secret value from a file that is mounted to a volume that is accessible to the function. You configure this method of accessing the secret when you deploy the function in the next step.

### Redeploy the function

1. In Cloud Shell, redeploy the `newCustomer` function with the secret:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `74b385a513176e19` | Provenance: `extracted_page`

gcloud functions deploy newCustomer \
   --gen2 \
   --runtime={{{project\_0.startup\_script.node\_gcp\_runtime | node\_gcp\_runtime}}} \
   --region={{{project\_0.default\_region|set at lab start}}} \
   --trigger-location={{{project\_0.default\_region|set at lab start}}} \
   --source=. \
   --entry-point=newCustomer \
   --trigger-event-filters=type=google.cloud.firestore.document.v1.created \
   --trigger-event-filters=database='(default)' \
   --trigger-event-filters-path-pattern=document='customers/{name}' \
   --set-secrets '/etc/secrets/api\_cred/latest=api-cred:latest'
   The *set-secrets* deploy command option specifies the mount path: /etc/secrets/api\_cred, and the secret path: /latest.

By referencing a secret as a volume, your function accesses the latest secret value from Secret Manager each time the file is read from disk.

Your function can also access a specific version of the secret value as an environment variable. View the documentation on [using secrets with Cloud Run functions](https://cloud.google.com/functions/docs/configuring/secrets) for more information.
2. After the function is deployed, verify that it has access to the secret:

gcloud functions describe newCustomer

The output from the `describe` command includes information about the secret. Here's a partial output from the command:

...
   secretVolumes:
   - mountPath: /etc/secrets/api\_cred
   projectId: '{{{project\_0.project\_id|Project\_ID}}}'
   secret: api-cred
   versions:
   - path: /latest
   version: latest
   ...

### Test the function

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910548/labs/621697
ID: `b259705c9fd7d070` | Provenance: `extracted_page`

1. To test the function, repeat the test from the previous task to add a new customer document from **Firestore Studio** in Cloud console.
2. To view the function's logs in the Cloud console, on the **Navigation menu** (), click **Cloud Run**.
3. Click the **newCustomer** function name.
4. To view the function's logs, click **Logs**.

Verify that the entry to log the value of the secret key is present:

secret: secret\_api\_key
   **Note:** While it is not a general practice to log the value of secrets, this step is used to confirm that the function has access to its value, and can then use the secret in its code.

Click **Check my progress** to verify the objective.
Use Secrets with Cloud Run functions.

## Congratulations!

In this lab, you set up a Firestore database, and developed an event-driven cloud function that is triggered when a new document is created in the database. You also developed a function to add a new field to a document when that document is updated.
You also created and accessed a secret from a Cloud Run function and used logs to verify the secret value.

## Next Steps / Learn More

To learn more about Cloud Run functions for Firestore and other topics, view the documentation:

- [Firestore triggers](https://cloud.google.com/functions/docs/calling/cloud-firestore)
- [Protocol Buffers](https://protobuf.dev/overview/)
- [Cloud Functions for Firebase](https://firebase.google.com/docs/functions)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 11, 2026**

**Lab Last Tested November 11, 2026**

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `798f573f92ababcb` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160

#### Checkpoints

Build a container image

Check my progress

/ 40

Modify the container and rebuild a container image

Check my progress

/ 20

Publishing a container image

Check my progress

/ 40

Build a container image

Check my progress

/ 40

Modify the container and rebuild a container image

Check my progress

/ 20

Publishing a container image

Check my progress

/ 40

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Docker is an open platform for developing, shipping, and running applications in containers. Docker helps you build, test, and deploy code faster, and it shortens the cycle between developing and running code. Docker does this by combining kernel containerization features with workflows and tooling that helps you manage and deploy your applications.

Docker lets you express the application build process by using a script, called a Dockerfile. Dockerfiles provide a low-level approach that offers flexibility at the cost of complexity. The Dockerfile is a manifest that details how to turn your source code into a container image.

Docker containers can be directly used in Cloud Run and Kubernetes, which allows them to be run on these platforms with ease. After learning the essentials of Docker, you will have the skill set to start developing containerized applications.

## Objectives

In this lab, you learn how to:

- Build, run, and debug Docker containers.
- Push Docker images to Artifact Registry, Google Cloud's container image repository.
- Pull Docker images from Artifact Registry.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `80685bdb063658e0` | Provenance: `extracted_page`

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `3132f4ab58aeaef2` | Provenance: `extracted_page`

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

## Task 1. Set up your environment

You execute the shell commands in this lab in a separate VM that has been pre-provisioned for the lab.

1. To start an SSH session on the VM, in **Cloud Shell**, execute the following command:

gcloud compute ssh lab-vm --zone={{{project\_0.default\_zone| Zone}}}
2. When prompted, type **Y** to continue.
3. For the passphrase, type **Enter** to not use any.
4. Type **Enter** again.
5. Grant permissions to the student user on the socket used by Docker:

sudo chmod 666 /var/run/docker.sock
6. To set your Project ID and region environment variables, run the following commands:

PROJECT\_ID={{{project\_0.project\_id| Project}}}
   REGION={{{project\_0.default\_region| Region}}}
   Ensure that you run all the lab commands in the tasks below in the SSH session in Cloud Shell.

## Task 2. Build a container image

In this task, you create a Docker container image by using a Dockerfile.

### Create a Dockerfile

1. Create a test directory and change to it:

mkdir test && cd test
2. Create the `Dockerfile`:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `5c40cc3ec5e0d4d7` | Provenance: `extracted_page`

cat > Dockerfile <<EOF
   # Use an official Node runtime as the parent image
   FROM node:lts
   # Set the working directory in the container to /app
   WORKDIR /app
   # Copy the current directory contents into the container at /app
   COPY . /app
   # Make the container's port 80 available to the outside world
   EXPOSE 80
   # Run app.js using node when the container launches
   CMD ["node", "app.js"]
   EOF
   **Note:** In this step, you assemble the container image by first selecting a parent or base image.

This is specified with the *FROM* instruction and the official Docker image for Node version lts (long term support).

The *WORKDIR* instruction sets the working directory in the container for any additional instructions that follow in the Dockerfile. For this lab, we use the /app directory as the container's working directory.

The *COPY* instruction copies directories or files from the source location to the destination path of the container image file system. Here, we copy files from the current directory to /app.

The *EXPOSE* instruction exposes the container's port so that it accepts connections on that port, which in this lab is port 80.

Finally, the *CMD* instruction provides the node command to execute the application in the running container.

### Develop your application

Next, you write the code for your Node.js application. This application is a simple HTTP server that listens for requests on port 80, and responds with a static message.

1. Create the app.js file with your application source code:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `9283ab1c5e7573b9` | Provenance: `extracted_page`

cat > app.js <<EOF
   const http = require('http');
   const hostname = '0.0.0.0';
   const port = 80;
   const server = http.createServer((req, res) => {
   res.statusCode = 200;
   res.setHeader('Content-Type', 'text/plain');
   res.end('Welcome to your first Docker container!\n');
   });
   server.listen(port, hostname, () => {
   console.log('Server running at http://%s:%s/', hostname, port);
   });
   process.on('SIGINT', function() {
   console.log('Caught interrupt signal and will exit');
   process.exit();
   });
   EOF
   **Note:** The application also implements the SIGINT handler function to log a message and exit gracefully when the container is stopped.
2. Verify the contents of the application source file:

cat app.js

### Build the container image

In this subtask, you build the container image from the Dockerfile by using the `docker build` command.

1. Run the `docker build` command:

docker build -t my-app:0.1 .

A partial command output is below:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `41ee8465c0c12f15` | Provenance: `extracted_page`

=> [internal] load dockerignore
   => => transferring context: 2B
   => [internal] load build definition from Dockerfile
   => => transferring dockerfile: 394B
   => [internal] load metadata for docker.io/library/node:lts
   => [1/3] FROM docker.io/library/node:lts@sha256:586cdef48f920dea2f47a954b8717601933aa1daa0a08264abf9144789abf8ae
   => => resolve docker.io/library/node:lts@sha256:586cdef48f920dea2f47a954b8717601933aa1daa0a08264abf9144789abf8ae
   => => sha256:b7483c70b94e9fbb68e91d64456ee147d120488f876d69efeae815ba164e8b54 2.21kB / 2.21kB
   ...
   ...
   => [internal] load build context
   => => transferring context: 912B
   => [2/3] WORKDIR /app
   => [3/3] COPY . /app
   => exporting to image
   => => exporting layers
   => => writing image sha256:8cf51a1aba351cf505cd6d8eefa966b
   => => naming to docker.io/library/my-app:0.1
   **Note:** This command builds the container image from the instructions in the Dockerfile in the current directory and tags the resulting image with the specified name and version. Google recommends to specify a tag to distinguish newer image versions from older ones.
2. View the list of images that were built:

docker images

REPOSITORY TAG IMAGE ID CREATED SIZE
   my-app 0.1 8cf51a1aba35 10 minutes ago 997MB
   **Note:** The command lists the base *node* image and the *my-app* image that you built. The size of the image is relatively small compared to other virtual machine images.
   **Note:** It can take up to **5** minutes after the image is built for this objective to be verified. If you don't receive a score right away, wait a few minutes and click **Check my progress** again, or continue with **Task 3** and check again later.

To verify the objective, click **Check my progress**.
   Build a container image

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `b183d8dc8fa54298` | Provenance: `extracted_page`

## Task 3. Run and test the application

After the container image is successfully built, you can run your application and test it to ensure that it behaves as expected.

### Run the container

1. To run the container, execute the command:

docker run -p 8080:80 --name my-app -d my-app:0.1
   **Note:** The *docker run* command starts the container with the specified name. The -p argument maps the host's port 8080 to the container's port 80, enabling requests to reach the server at http://localhost:8080. The -d argument runs the container in the background.
2. To view a list of running containers, execute the command:

docker ps

CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES
   46c209a1fd87 my-app:0.1 "docker-entrypoint.s…" 19 seconds ago Up 17 seconds 0.0.0.0:8080->80/tcp my-app

### Test the application

1. To test the application, send it a HTTP request by using the `curl` command:

curl http://localhost:8080
2. Verify the application response:

Welcome to your first Docker container!
3. Stop the container by executing the `docker stop` command:

docker stop [CONTAINER ID]

Replace [CONTAINER ID] with the value of the CONTAINER ID from the output of the command that was executed in the previous subtask.

## Task 4. Modify the container

You can have multiple versions of your containerized applications that share common layers in the image. In this task, you create another version of the containerized application and test both versions.

### Modify the application code

1. In the `test` directory, update the content of the `app.js` file:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `c54d7175dc037832` | Provenance: `extracted_page`

cat > app.js <<EOF
   const http = require('http');
   const url = require('url');
   const hostname = '0.0.0.0';
   const port = 80;
   const server = http.createServer((req, res) => {
   res.statusCode = 200;
   res.setHeader('Content-Type', 'text/plain');
   console.log('Received request with URL: ?%s', req.url);
   var q = url.parse(req.url, true).query;
   res.end(q.user + ', Welcome to your first Docker container!\n');
   });
   server.listen(port, hostname, () => {
   console.log('Server running at http://%s:%s/', hostname, port);
   });
   process.on('SIGINT', function() {
   console.log('Caught interrupt signal and will exit');
   process.exit();
   });
   EOF
   **Note:** The modified application code adds the value of a *user* query parameter that is passed in the HTTP request in the application response.
2. Verify the contents of the modified application source file with the `cat` command:

cat app.js

### Rebuild the container image

1. Rebuild the image with a new tag:

docker build -t my-app:0.2 .
2. Verify the output of the `docker build` command:

=> [internal] load build definition from Dockerfile
   => => transferring dockerfile: 394B
   => [internal] load .dockerignore
   => => transferring context: 2B
   => [internal] load metadata for docker.io/library/node:lts
   => [1/3] FROM docker.io/library/node:lts@sha256:586cdef48f920dea2f47a954b8717601933aa1daa0a08264abf9144789abf8ae
   => [internal] load build context
   => => transferring context: 691B
   => CACHED [2/3] WORKDIR /app
   => [3/3] COPY . /app
   => exporting to image
   => => exporting layers
   => => writing image sha256:5fc2d7a43c4678da17daf204ef4b071f2da869ead758864622d90d880a40c24b
   => => naming to docker.io/library/my-app:0.2

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `5a71f5d3282400d4` | Provenance: `extracted_page`

As seen in the output, in the new container image only layers from Step 3 and below are modified because changes were made in the app.js source file.

### Run the new container

1. To run the new container, execute the command:

docker run -p 8080:80 --name my-app-2 -d my-app:0.2
2. To view a list of running containers, execute the command:

docker ps

CONTAINER ID IMAGE COMMAND CREATED STATUS PORTS NAMES
   7071749fe0f6 my-app:0.2 "docker-entrypoint.s…" 10 seconds ago Up 10 seconds 0.0.0.0:8081->80/tcp my-app-2

### Test the application

1. To test the application, send it a HTTP request by using `curl`:

curl http://localhost:8080?user=Learner
2. Verify the application response:

Learner, Welcome to your first Docker container!
   **Note:** The response contains the value of the *user* argument that was passed in the request to the container that is running the image version 0.2 of the application.

Click **Check my progress** to verify the objective.
   Modify the container and rebuild the container image.

## Task 5. Troubleshooting

There are some easy techniques to troubleshoot your containerized applications. We review some of these methods in this task.

### View container logs

1. First, retrieve the ID of the container whose logs you need to view:

docker ps
2. To view the container logs, run the `docker logs` command:

docker logs [CONTAINER ID]

Replace the CONTAINER ID with the initial characters of the container ID that uniquely identifies it from the output of the previous command. To tail the log's output as the container is running, use the -f option with the *logs* command.

Server running at http://0.0.0.0:80/
   Received request with URL: ?/?user=Learner

### Start a shell inside the container

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `2511699694be06c5` | Provenance: `extracted_page`

You can start an interactive shell inside a running container to troubleshoot it.

1. To start an interactive `Bash` session, run:

docker exec -it [CONTAINER ID] bash

root@7071749fe0f6:/app#
2. From within this shell, to troubleshoot issues, you can inspect the container file system and other data files that your application might use.

ls
3. Exit the `Bash` shell:

exit

### Examine container metadata

1. To view a container's metadata, run:

docker inspect [CONTAINER ID]

Here's a partial output from the command:

[
   {
   "Id": "7071749fe0f66b8b1953bbb6f28f159bd5dbeae079595675e2591d32d87ae5dc",
   "Created": "2023-02-23T18:08:34.286519913Z",
   "Path": "docker-entrypoint.sh",
   "Args": [
   "node",
   "app.js"
   ],
   "State": {
   "Status": "running",
   "Running": true,
   "Paused": false,
   "Restarting": false,
   "OOMKilled": false,
   "Dead": false,
   "Pid": 1099,
   "ExitCode": 0,
   "Error": "",
   "StartedAt": "2023-02-23T18:08:34.785098365Z",
   "FinishedAt": "0001-01-01T00:00:00Z"
   },
   "Image": "sha256:5fc2d7a43c4678da17daf204ef4b071f2da869ead758864622d90d880a40c24b",
   "ResolvConfPath": "/var/lib/docker/containers/7071749fe0f66b8b1953bbb6f28f159bd5dbeae079595675e2591d32d87ae5dc/resolv.conf",
   "HostnamePath": "/var/lib/docker/containers/
   ...
   ...
   }
   ]
   **Note:** By default, the *inspect* command provides detailed metadata information in a JSON array. You can filter the results with the *--format* argument to inspect specific fields in the output.

## Task 6. Publishing a container image

Artifact Registry is a Google Cloud service that is used to store and manage software artifacts in private repositories, including container images, and software packages.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `00083ddc68ad045a` | Provenance: `extracted_page`

In this task, you push your container images to Artifact Registry making them available for deployment to other environments such as staging, and production, which make up your software delivery lifecycle.

### Create an image repository

Before you can push any container images to Artifact Registry, you must first create a repository.

1. In the Google Cloud console, in the **Navigation menu** (), click **View all products**. Then, under **CI/CD** Categories, navigate to **Artifact Registry > Repositories**.
2. In the **Create repository** page, provide the following information, and leave the remaining settings as their defaults:

|  |  |
   | --- | --- |
   | **Property** | **Value** (type or select) |
   | **Name** | **my-repo** |
   | **Format** | **Docker** |
   | **Location type** | **Region** |
   | **Region** |  |
3. Click **Create**.

### Authenticate Docker to use the repository

Before you can push or pull images to or from the repository, you must configure Docker to authenticate requests to the repository in Artifact Registry.

1. To set up authentication to Docker repositories in the region , in the VM shell, run the following command:

gcloud auth configure-docker ${REGION}-docker.pkg.dev
2. When prompted, type **Y**.

The full name of the repository that you created is: -docker.pkg.dev//my-repo.

Docker image repository names use the format: *[location]-docker.pkg.dev* in Artifact Registry.

### Push the container to Artifact Registry

1. To push a container image to your private registry hosted by Artifact Registry, you need to first tag the image with the repository name:

docker build -t ${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo/my-app:0.2 .
2. List the Docker images that you built:

docker images

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `be5bb242f426f992` | Provenance: `extracted_page`

REPOSITORY TAG IMAGE ID CREATED SIZE
   my-app 0.2 9b1ef4854d32 4 minutes ago 997MB
   us-east1-docker.pkg.dev/qwiklabs-gcp-02-7c092125ce3a/my-repo/my-app 0.2 9b1ef4854d32 4 minutes ago 997MB
   my-app 0.1 8cf51a1aba35 5 minutes ago 997MB
3. To push the image to Artifact Registry, run the following command:

docker push ${REGION}-docker.pkg.dev/$PROJECT\_ID/my-repo/my-app:0.2

The output of this command is similar to:

The push refers to repository [east1-docker.pkg.dev/qwiklabs-gcp-02-7c092125ce3a/my-repo/my-app]
   b29bce04ddbb: Pushed
   9ba0e19073ee: Pushed
   3c397285cb7e: Pushed
   a8d01c684adc: Pushed
   56c4ec92f013: Pushed
   4c92897e605e: Pushed
   0b6859e9fff1: Pushed
   11829b3be9c0: Pushed
   dc8e1d8b53e9: Pushed
   9d49e0bc68a4: Pushed
   8e396a1aad50: Pushed
   0.2: digest: sha256:383ffb5213f92e33dedb49042c0f070a9f76f263621226de20499dffd863b3df size: 2628
4. After the command completes, in the Google Cloud console, in the **Navigation menu** (), click **View all products**. Then, under the **CI/CD** Categories, navigate to **Artifact Registry > Repositories**.
5. Click the **my-repo** repository to display the **my-app** Docker container image.

Click **Check my progress** to verify the objective.
Publish a container image.

## Task 7. Pull and test the container image

In this task, you start with a fresh environment and then pull the container image from Artifact Registry to test it. To simulate another environment, you stop and remove all containers and images from your shell environment that were created in the previous tasks in this lab.

### Stop and remove containers

1. To stop all running containers, execute the following command:

docker stop $(docker ps -q)
2. To remove all containers, execute the following command:

docker rm $(docker ps -aq)

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `bb0d2472d09b6f89` | Provenance: `extracted_page`

### Remove all container images

1. To remove the registry-tagged container image, execute the following command:

docker rmi ${REGION}-docker.pkg.dev/$PROJECT\_ID/my-repo/my-app:0.2
   **Note:** This command does not remove the container image from the registry.
2. To remove all other images, execute the following command:

docker rmi -f $(docker images -aq)
3. Verify that no container images exist in your VM environment:

docker images

REPOSITORY TAG IMAGE ID CREATED SIZE

You should now have a fresh host environment without any local images.

### Test the image

Test the image by pulling it from Artifact Registry.

1. To pull the image from Artifact Registry, execute the following command:

docker pull ${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo/my-app:0.2
2. To list the image, execute the following command:

docker images
3. To run the container, execute the following command:

docker run -p 8080:80 -d ${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo/my-app:0.2
4. To test the application, run:

curl http://localhost:8080?user=Learner
   **Note:** This task demonstrates container portability where you can run containerized applications on other VMs or environments with Docker, and without the need to install any application dependencies on the host machine. The container images can be hosted on public or private registries which should be accessible by Docker.

## Congratulations!

Congratulations on completing this lab on the fundamentals of creating containers with Docker. In this lab, you:

- Built container images with Docker and ran Docker containers.
- Pushed Docker images to Artifact Registry, Google Cloud's container image repository.
- Pulled Docker images from Artifact Registry and ran them in a fresh environment to verify container portability.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620160
ID: `5564c4d9610bf36f` | Provenance: `extracted_page`

### Next Steps / Learn More

For more information about Docker, and Artifact Registry, view the documentation:

- [Docker documentation](https://www.docker.com/)
- [Docker command reference](https://docs.docker.com/reference/)
- [Artifact Registry](https://cloud.google.com/artifact-registry)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Lab Last Tested November 11, 2026**

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `cb4ff68fa9472634` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162

#### Checkpoints

Configure your environment and project

Check my progress

/ 30

Build and run an application on Cloud Run

Check my progress

/ 70

Configure your environment and project

Check my progress

/ 30

Build and run an application on Cloud Run

Check my progress

/ 70

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Buildpacks are another approach for building container images and provide an alternate approach to turn your source code into a container image. Buildpacks are distributed and executed in images called builders. Each builder can have one or more buildpacks. A builder turns your source code into a container image. The buildpacks do the actual work to build and package the container image that you can deploy to Cloud Run or run with Docker locally.

You can create your own buildpacks, or use those provided by multiple vendors. Google Cloud's buildpacks allow developers to create and deploy containerized applications without the need to install Docker locally, or create a Dockerfile. Buildpacks are also built into Cloud Run to enable a source-based deployment workflow.

## Objectives

In this lab, you:

- Build an application with `pack`, a command-line tool that is used with builders to create container images from source code.
- Use the Google Cloud's buildpacks builder to build a container image.
- Run and test the container locally with Docker.
- Build and redeploy the container to Cloud Run.

## Setup

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `57d1d5896ebcdbcb` | Provenance: `extracted_page`

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `c1a83b64a65e4665` | Provenance: `extracted_page`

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

## Task 1. Configure your environment and project

In this task, you set environment variables, and configure your Cloud Shell environment.

### Configure your Cloud Shell environment

1. To set your project ID and region environment variables, in Cloud Shell, run the following commands:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|us-central1}}}
2. Set the compute region in Cloud Shell:

gcloud config set compute/region $REGION

### Enable Google APIs

- To use Cloud Run, and the Google Translate API later in this lab, enable relevant APIs for your project:

gcloud services enable artifactregistry.googleapis.com run.googleapis.com translate.googleapis.com

Click **Check my progress** to verify the objective.
Enabled Google APIs

## Task 2. Build and run an application with Docker

In this task, you build a sample application with the `pack` command line tool and the Google Cloud's buildpacks builder.

### Develop the application

1. Create an `app` directory and change to it:

mkdir app && cd app
2. Copy the sample `python` application for this lab from Cloud Storage, and extract the contents from the archive:

gcloud storage cp gs://cloud-training/CBL513/sample-apps/sample-py-app.zip . && unzip sample-py-app
3. View the sample application files and source code:

ls sample-py-app

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `7bff1c46ec1a0996` | Provenance: `extracted_page`

cat sample-py-app/main.py
   Because the Python buildpack does not generate a default container entry-point for the application, we use a *Procfile* to configure the application's start command.

The application is written in Python and returns a sample welcome message in response to a request made to the application.

### Build the container

1. Change to the sample application directory:

cd sample-py-app
2. Update the `pack` binary in Cloud Shell:

(curl -sSL "https://github.com/buildpacks/pack/releases/download/v0.39.0/pack-v0.39.0-linux.tgz" | sudo tar -C /usr/local/bin/ --no-same-owner -xzv pack)
   [pack](https://buildpacks.io/docs/for-platform-operators/how-to/integrate-ci/pack/) is a command-line interface (CLI) tool used to build container images from application source code using Cloud Native Buildpacks (CNBs).
3. To build the container, run `pack`:

pack build --builder=gcr.io/buildpacks/builder sample-py-app

A partial output is similar to:

...
   ...
   [exporter] Setting default process type 'web'
   [exporter] Saving sample-py-app...
   [exporter] \*\*\* Images (9f9f9a48fd46):
   [exporter] sample-py-app
   [exporter] Adding cache layer 'google.python.pip:pip'
   [exporter] Adding cache layer 'google.python.pip:pipcache'
   Successfully built image sample-py-app
   **Note:** With *pack*, you did not need to write and provide a *Dockerfile*  to build the container image.
4. To view the images downloaded and built in your Cloud Shell host, run:

docker images

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `3f9c8c640a9f1f76` | Provenance: `extracted_page`

REPOSITORY TAG IMAGE ID CREATED SIZE
   gcr.io/buildpacks/builder latest 514fb6f1bbfe 29 hours ago 804MB
   gcr.io/buildpacks/gcp/run v1 22db1b5e48e3 29 hours ago 177MB
   buildpacksio/lifecycle 0.16.0 67e021546a3f 43 years ago 30.5MB
   sample-py-app latest 9f9f9a48fd46 43 years ago 571MB
5. Run the container locally in Docker by passing in the PORT environment variable to the application and binding the host's port 8080 to the container port:

docker run -it -e PORT=8080 -p 8080:8080 -d sample-py-app
   The application code listens on the port that is provided in the environment variable, in this case, port 8080.
6. Test the containerized application with the `curl` command:

curl http://localhost:8080/

You should see the following message as a response:

Welcome to this sample app, built with Buildpacks.

## Task 3. Build and run an application on Cloud Run

Typically, as a next step in your development and deployment lifecycle, you should push the container image that you built in the previous task to Artifact Registry, and then deploy the image to a container-based environment like Google Kubernetes Engine or Cloud Run.

In this task, you modify the sample application code, then build and deploy the containerized application directly from source with Cloud Run.

### Modify the application code

You modify the sample application code to use the Google Translation API that translates a piece of text from English to Spanish.

1. Edit the `main.py` file with an editor of your choice, for example, **vi** or **nano**. You can also click **Open Editor** from the Cloud Shell menu to edit the file.
2. Replace the entire contents of the `main.py` file with the code below:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `7575191afeaf0068` | Provenance: `extracted_page`

from flask import Flask, request
   import google.auth
   from google.cloud import translate
   app = Flask(\_\_name\_\_)
   \_, PROJECT\_ID = google.auth.default()
   TRANSLATE = translate.TranslationServiceClient()
   PARENT = 'projects/{}'.format(PROJECT\_ID)
   SOURCE, TARGET = ('en', 'English'), ('es', 'Spanish')
   @app.route('/', methods=['GET', 'POST'])
   def index():
   """ reset all variables """
   text = translated = None
   if request.method == 'POST':
   text = request.get\_json().get('text').strip()
   if text:
   data = {
   'contents': [text],
   'parent': PARENT,
   'target\_language\_code': TARGET[0],
   }
   """ handle older call for backwards-compatibility """
   try:
   rsp = TRANSLATE.translate\_text(request=data)
   except TypeError:
   rsp = TRANSLATE.translate\_text(\*\*data)
   translated = rsp.translations[0].translated\_text
   """ create context """
   context = {
   'trtext': translated
   }
   return context
   if \_\_name\_\_ == "\_\_main\_\_":
   """ Dev only: run python main.py and open http://localhost:8080 """
   import os
   app.run(host="localhost", port=int(os.environ.get('PORT', 8080)), debug=True)
   The application code uses the Google Translate API to translate a piece of text passed in a JSON request from English to Spanish.

### Build and deploy the container

1. To build and deploy the container on Cloud Run, execute the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `5a75081dd363eea2` | Provenance: `extracted_page`

gcloud run deploy sample-py-app --source . --region=${REGION} --allow-unauthenticated
   The *allow-unauthenticated* option enables access to the service without requiring any authentication.
2. When prompted, type **Y** to accept the default repository that is created in Artifact Registry to store the container image.
3. When the command completes, a Cloud Run service named `sample-py-app` is created.

The command output is similar to:

Building using Buildpacks and deploying container to Cloud Run service [sample-py-app] in project [qwiklabs-gcp-00-0d56d42aca1a] region [asia-east1]
   OK Building and deploying new service... Done.
   OK Creating Container Repository...
   OK Uploading sources...
   OK Building Container... Logs are available at [https://console.cloud.google.com/cloud-build/builds/8bea2ded-4745-41f9-a82d-128e409daa20?project=34240880885].
   OK Creating Revision...
   OK Routing traffic...
   OK Setting IAM Policy...
   Done.
   Service [sample-py-app] revision [sample-py-app-00001-nec] has been deployed and is serving 100 percent of traffic.
   Service URL: https://sample-py-app-ulvp7xw3bq-de.a.run.app

### Test the Cloud Run service

1. Set an environment variable for the Cloud Run service that was created in the previous step:

SERVICE\_URL=$(gcloud run services describe sample-py-app --region=${REGION} --format="value(status.url)"); echo $SERVICE\_URL
2. To test the service, execute the `curl` command:

curl $SERVICE\_URL -H 'Content-Type: application/json' -d '{"text" : "Welcome to this sample app, built with Google Cloud buildpacks."}'

The service responds with the translated text:

{"trtext":"Bienvenido a esta aplicaci\u00f3n de muestra, creada con paquetes de compilaci\u00f3n de Google Cloud."}

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620162
ID: `84024e6e3097f8b7` | Provenance: `extracted_page`

Click **Check my progress** to verify the objective.
Deploy an application on Cloud Run

## Congratulations!

In this lab, you built an application with the `pack` command, and the Google Cloud's buildpacks builder to build a container image for a sample python application. You first ran and tested the container locally with Docker before rebuilding and deploying the container to Cloud Run.

### Next Steps / Learn More

For more information, view the documentation:

- [Google Cloud's buildpacks](https://cloud.google.com/docs/buildpacks/overview)
- [Cloud Run](https://cloud.google.com/run)

Learn about Google Cloud's buildpacks for different container platforms such as GKE, Anthos, and Container-Optimized OS:

- [Google Cloud's buildpacks github repository](https://github.com/GoogleCloudPlatform/buildpacks)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Lab Last Tested November 12, 2026**

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `491b6ee6f4a4ec1c` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168

#### Checkpoints

Enable Relevant APIs

Check my progress

/ 20

Build a container image with Cloud Build

Check my progress

/ 30

Deploy the container to Cloud Run

Check my progress

/ 30

Test the application on Cloud Run

Check my progress

/ 20

Enable Relevant APIs

Check my progress

/ 20

Build a container image with Cloud Build

Check my progress

/ 30

Deploy the container to Cloud Run

Check my progress

/ 30

Test the application on Cloud Run

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

[Cloud Run](https://cloud.google.com/run) is a fully managed compute platform that allows you to run stateless containers that are invocable with HTTP requests. You can deploy code written in any programming language on Cloud Run if you can build a container image from it. You can use the source-based deployment option that builds the container for you when developing your application in Go, Node.js, Python, Java, .NET Core, or Ruby.

Cloud Run is serverless, and runs your containers on Google's scalable infrastructure. It's built on Knative, and lets you choose to run your containers either fully managed with Cloud Run, or in your Google Kubernetes Engine cluster with Cloud Run on GKE.

Cloud Run works well with other services on Google Cloud, so you can build full-featured applications without spending too much time operating, configuring, and scaling your Cloud Run service.

## Objectives

In this lab, you:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `e3fd97a0d01d5986` | Provenance: `extracted_page`

- Use Cloud Build to create a Docker container image for your application.
- Deploy the container image to Cloud Run.
- Run and test the containerized application.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

**gcloud** is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab-completion.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `6e6555fb895081d7` | Provenance: `extracted_page`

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

## Task 1. Configure your project and environment

In this task, you set environment variables for your Cloud Shell environment, and enable the relevant Google APIs for use in this lab.

1. Sign in to the Google Cloud console with your lab credentials, and open the **Cloud Shell** terminal window.
2. To set your project ID and region environment variables, in Cloud Shell, run the following commands:

PROJECT\_ID=$(gcloud config get-value project)
   REGION={{{project\_0.default\_region|Region}}}
3. To enable relevant APIs, run the following command:

gcloud services enable artifactregistry.googleapis.com \
   cloudbuild.googleapis.com \
   run.googleapis.com

To verify the objective, click **Check my progress**.
Enable relevant APIs.

## Task 2. Test the application locally

In this task, you copy a sample Node.js application. Then, you build and run it locally in your Cloud Shell environment.

### Copy the application

1. Create an `app` directory, and make it the current working directory:

mkdir app && cd app
2. To copy the app from Cloud Storage, and extract it's files, execute the following command:

gcloud storage cp gs://cloud-training/CBL515/sample-apps/sample-node-app.zip . && unzip sample-node-app

### Install application dependencies

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `99ebf47248b2ded9` | Provenance: `extracted_page`

1. Change to the app directory:

cd sample-node-app
2. To view the application source code, view the contents of the `server.js` file in the top-level directory:

cat server.js
   This is the main application entry point. This sample application is a basic retail service that provides an API that returns product data when requests are made to the application over HTTP.
3. To install the app's dependency modules locally, execute the following command:

npm install

### Test the application

1. To run the app locally, execute the following command:

node server.js

You should see the following output:

Sample-node-app listening on port 8080!
2. To open a second **Cloud Shell** terminal window, in the Cloud Shell navigation bar, click ().
3. Test the sample API by making a few HTTP requests to the application:

curl http://localhost:8080/service/products | jq
   We use the command line tool *jq* to parse and format the JSON response from the application.

The application should respond with a list of products:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `5d08d133562d19ea` | Provenance: `extracted_page`

[
   {
   "id": "1YMWWN1N4O",
   "name": "Home Barista Kit",
   "description": "Always wanted to brew coffee with Chemex and Aeropress at home?",
   "picture": "static/img/products/barista-kit.jpg",
   "cost": 124,
   "categories": [
   "cookware"
   ]
   },
   {
   "id": "L9ECAV7KIM",
   "name": "Terrarium",
   "description": "This terrarium will look great in your white painted living room.",
   "picture": "static/img/products/terrarium.jpg",
   "cost": 36.45,
   "categories": [
   "gardening"
   ]
   },
   {
   "id": "2ZYFJ3GM2N",
   "name": "Film Camera",
   "description": "This camera looks like it's a film camera, but it's actually digital.",
   "picture": "static/img/products/film-camera.jpg",
   "cost": 2245,
   "categories": [
   "photography",
   "vintage"
   ]
   },
   {
   "id": "LS4PSXUNUM",
   "name": "Metal Camping Mug",
   "description": "You probably don't go camping that often but this is better than plastic cups.",
   "picture": "static/img/products/camp-mug.jpg",
   "cost": 24.33,
   "categories": [
   "cookware"
   ]
   },
   {
   "id": "9SIQT8TOJO",
   "name": "City Bike",
   "description": "This single-gear bike probably cannot climb the hills of San Francisco.",
   "picture": "static/img/products/city-bike.jpg",
   "cost": 789.5,
   "categories": [
   "cycling"
   ]
   },
   {
   "id": "6E92ZMYYFZ",
   "name": "Air Plant",
   "description": "Have you ever wondered whether air plants need water? Buy one and figure out.",
   "picture": "static/img/products/air-plant.jpg",
   "cost": 12.3,
   "categories": [
   "gardening"
   ]
   }
   ]
4. Make a second API request to fetch a specific product by ID:

curl http://localhost:8080/service/products/1YMWWN1N4O | jq

The application should respond with details about the specific product:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `f3939122d3cd4d4b` | Provenance: `extracted_page`

{
   "id": "1YMWWN1N4O",
   "name": "Home Barista Kit",
   "description": "Always wanted to brew coffee with Chemex and Aeropress at home?",
   "picture": "static/img/products/barista-kit.jpg",
   "cost": 124,
   "categories": [
   "cookware"
   ]
   }
5. To exit the application, in the first Cloud Shell terminal window, type Ctrl+C.

## Task 3. Containerize the application with Cloud Build

Cloud Build is a service that executes your builds on Google Cloud. With Cloud Build, you can continuously build, test, and deploy your application by using a continuous integration and delivery (CI/CD) pipeline.

To provide instructions to Cloud Build, you create a build configuration file that contains a set of tasks. These instructions can configure builds to fetch dependencies, run unit and integration tests, perform static analysis, and create artifacts with build tools like docker, gradle, maven, and others.

In this task, you use Cloud Build to build a Docker container for your application, and push the resulting container image to a repository in Artifact Registry.

### Create the repository

1. On the Google Cloud console title bar, in the **Search** field, type **Artifact Registry**, click **Search**, and then click **Artifact Registry**.
2. Click the **( Pin)** next to **Artifact Registry**.
3. Click **Create Repository**.
4. In the **Create repository** page, provide the following information, and leave the remaining settings as their defaults:

|  |  |
   | --- | --- |
   | **Name** | **my-repo** |
   | **Format** | **Docker** |
   | **Location type** | **Region** |
   | **Region** |  |
5. Click **Create**, and wait for the repository to be created.

### Authenticate Docker to use the repository

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `1ec260fae36357be` | Provenance: `extracted_page`

Before you can push images to the repository, you must configure Docker to authenticate requests to the repository in Artifact Registry.

1. To set up authentication to Docker repositories in the region , in Cloud Shell, run the following command:

gcloud auth configure-docker ${REGION}-docker.pkg.dev
2. When prompted, type **Y**.

### Create the build configuration file

To provide instructions to Cloud Build, you create a build configuration file that contains a set of tasks. These instructions can configure builds to fetch dependencies, run unit and integration tests, perform static analysis, and create artifacts with builders like docker, gradle, maven, and others.

1. Set an environment variable for the repository name:

REPO=${REGION}-docker.pkg.dev/${PROJECT\_ID}/my-repo
2. Create the build configuration file:

cat > cloudbuild.yaml <<EOF
   steps:
   - name: 'gcr.io/cloud-builders/docker'
   args: [ 'build', '-t', '${REPO}/sample-node-app-image', '.' ]
   images:
   - '${REPO}/sample-node-app-image'
   EOF
3. View the `cloudbuild.yaml` file:

cat cloudbuild.yaml
   The build step builds a container image by using the docker builder from source code and the Dockerfile which are located in the current directory. The built image is then pushed to the repository in Artifact Registry.

### Build the container

1. To build the container with **Cloud Build**, execute the following command:

gcloud builds submit --region=$REGION --config=cloudbuild.yaml

Here's similar (partial) output from the command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `707e5a4ffdafaf02` | Provenance: `extracted_page`

...
   ...
   b3389e626b47: Pushed
   38610c0cfc18: Pushed
   latest: digest: sha256:b6007afa5e8fb05d8ac617ddf5fee8d58cc6ba8901038c97f8e360520c5fdbf4 size: 3051
   DONE
   ----------------------------------------------------------------------------------------------------------------------------------------
   ID: f803a828-dc50-41cb-bc94-71dfb8c83648
   CREATE\_TIME: 2023-02-28T18:28:41+00:00
   DURATION: 1M23S
   SOURCE: gs://qwiklabs-gcp-02-26de4317fac8\_cloudbuild/source/1677608919.352478-c157fa4ae8544b3dbba23b5f29145286.tgz
   IMAGES: asia-east1-docker.pkg.dev/qwiklabs-gcp-02-26de4317fac8/my-repo/sample-node-app-image (+1 more)
   STATUS: SUCCESS

Cloud Build first uploads your application source code and other files from the specified directory to Cloud Storage. It then builds the container image that contains your application from the instructions specified in the build configuration and Dockerfile, tags the image with the specified image name, and pushes the image to the repository in Artifact Registry.

### View build history

1. On the Google Cloud console title bar, in the **Search** field, type **Cloud Build**, click **Search**, and then click **Cloud Build**.
2. For **Region**, select .
3. Click the build ID for the build at the top of the list.

The details of the build, including the build log, are displayed.

### View the container image in Artifact Registry

1. After the build command completes, in the Google Cloud console, in the navigation menu (), click **Artifact Registry > Repositories**.
2. Click the **my-repo** repository to display the **sample-node-app-image** container image.

To verify the objective, click **Check my progress**.
Build a container image with Cloud Build.

## Task 4. Deploy the container to Cloud Run

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `d1f37e36ee270b9c` | Provenance: `extracted_page`

With the container image built, you can now deploy it to Cloud Run. There are two approaches for deploying to Cloud Run:

- [Managed Cloud Run](https://cloud.google.com/run): A fully managed service model where the entire container lifecycle is managed by Cloud Run. You use this approach in this lab.
- [Cloud Run on Anthos](https://cloud.google.com/run/docs/gke/setup): Cloud Run with an extra layer of control, which lets you bring your own clusters and pods from GKE.

In this task, you deploy your container image to the fully managed Cloud Run service on Google Cloud.

1. To deploy the container image, in Cloud Shell, execute the following command:

gcloud run deploy sample-node-app --image ${REPO}/sample-node-app-image --region $REGION --allow-unauthenticated
   The *allow-unauthenticated* option enables access to the service without requiring any authentication.
2. After the command completes, in the Google Cloud console, in the navigation menu () click **Cloud Run**.
3. To display the details of the Cloud Run service, click the **sample-node-app** service name.

To verify the objective, Click **Check my progress**.
Deploy the container image to Cloud Run.

## Task 5. Test the application on Cloud Run

1. To verify that the service is running, and available to accept requests, in Cloud Shell, execute the following command:

gcloud run services list

The output of the command is similar to:

✔
   SERVICE: sample-node-app
   REGION: asia-east1
   URL: https://sample-node-app-dduno3adrq-uc.a.run.app
   LAST DEPLOYED BY: student-04-329a97f025fd@qwiklabs.net
   LAST DEPLOYED AT: 2023-02-28T22:21:04.803928Z
2. Extract the service URL into an environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910628/labs/620168
ID: `87586e478c5d7b49` | Provenance: `extracted_page`

SERVICE\_URL=$(gcloud run services describe sample-node-app --region=$REGION --format='value(status.url)'); echo "SERVICE\_URL=$SERVICE\_URL"
3. Invoke `curl` with the service's `service/products` endpoint and pipe the output to the `jq` command to format the response:

curl ${SERVICE\_URL}/service/products | jq

The output should be similar to that received from the application when you run it locally in an earlier task.

To verify the objective, click **Check my progress**.
Test the application that is deployed on Cloud Run.

## Congratulations!

In this lab, you:

- Used Cloud Build to create a Docker container image for your application, and deployed the container image to Cloud Run.
- You also tested the application locally and on Cloud Run to verify that it works as expected.

### Next Steps / Learn More

For more information, view the documentation on:

- [Cloud Build](https://cloud.google.com/build/docs/overview)
- [Cloud Run](https://cloud.google.com/run/)

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 12, 2026**

**Lab Last Tested November 12, 2026**

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `ceb9ea55a05a2a2f` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957

#### Checkpoints

Public Cloud Run Service

Check my progress

/ 25

Create service account

Check my progress

/ 25

Minimum balance log entry of 500

Check my progress

/ 25

Minimum balance log entry of 700

Check my progress

/ 25

Public Cloud Run Service

Check my progress

/ 25

Create service account

Check my progress

/ 25

Minimum balance log entry of 500

Check my progress

/ 25

Minimum balance log entry of 700

Check my progress

/ 25

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

The principle of least privilege states that a resource should only have access to the exact set of resources it needs in order to function. For example, if a service is performing an automated database backup, the service should be restricted to read-only permissions on exactly one database. Similarly, if a service is only responsible for encrypting data, it should not have permissions for decrypting data.

In Cloud Run, if a service is deployed without specifying a service account, a default service account is used. The default service account used is the Compute Engine service account which has the broad Editor role on the project. Because of policy binding inheritance, this service account has read and write permissions on most resources in your project. While convenient, it's an inherent security risk as resources can be created, modified, or deleted with this service account.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `68d76b916d81a403` | Provenance: `extracted_page`

To mitigate this risk and implement the principle of least privilege, you should create a service account that serves as the service's identity, and grant the minimum set of permissions to the account that are required for the service's functionality.

### Objectives

In this lab, you learn to:

- Configure your environment and enable the Cloud Run API.
- Create and deploy a public Cloud Run service.
- Test the service with unauthenticated requests.
- Create a service account with minimum permissions.
- Use the gcloud CLI to authenticate with the service account, and invoke a Cloud Run service.
- Implement least privilege by granting the minimum set of permissions required to invoke a service on Cloud Run.

### Prerequisites

These labs are based on intermediate knowledge of Google Cloud. While the steps required are covered in the content, it would be helpful to have familiarity with any of the following products:

- IAM
- Cloud Run

## Setup and requirements

#### Before you click the Start Lab button

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

This Google Skills hands-on lab lets you do the lab activities yourself in a real cloud environment, not in a simulation or demo environment. It does so by giving you new, temporary credentials that you use to sign in and access Google Cloud for the duration of the lab.

#### What you need

To complete this lab, you need:

- Access to a standard internet browser (Chrome browser recommended).
- Time to complete the lab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `1a111e66574c993e` | Provenance: `extracted_page`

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

**Note:** Using your own Google Cloud account for this lab may incur extra charges.
7. Click through the subsequent pages:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `42090ce5aee89422` | Provenance: `extracted_page`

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

## Task 1. Configure the environment

Set up environment variables in Cloud Shell to make the provisioning process more flexible.

1. Enable Cloud Run API:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `2c0a4216b0d97370` | Provenance: `extracted_page`

gcloud services enable run.googleapis.com
2. Create a LOCATION environment variable:

LOCATION={{{project\_0.default\_region|REGION}}}
3. Set the default Cloud Run region:

gcloud config set run/region $LOCATION

## Task 2. Create and deploy a public service

### Requirements

Quickway parking has a Cloud Run billing service that they would like to be made more secure. In this task, you:

- Deploy the *billing service* from an image.
- Test the service by invoking it without any authentication.

### Deploying with Cloud Run

The Quickway development team already has an image of the billing application available on Google Cloud.

1. Deploy the billing application image to Cloud Run:

gcloud run deploy billing-service \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --allow-unauthenticated
2. Assign the URL of the new service to an environment variable:

BILLING\_SERVICE\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service")
3. Invoke the service without any authorization:

curl -X POST -H "Content-Type: application/json" $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 100}'
   The service does not generate any output when invoked.
4. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
5. Click the link to the *billing-service*.
6. To view the service logs, click **Logs**.
7. Add the log filter `minBalance` to view the minimum balance received in the request made to the service.
8. From the left-hand menu, navigate to **Services** to go to the service details page.
9. Select the *billing-service* by checking the box to the left of the green check mark.
10. Click **Permissions**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `f065aa29a1da1494` | Provenance: `extracted_page`

The Security team has spotted something in the security settings. Can you see what part of the above configuration has them so concerned?

Take a closer look at the authentication applied. Currently **anyone on the internet** can call the billing service. This is indicated by the *allUsers* identity that has the *Cloud Run Invoker* role.

When the Billing service was originally deployed, it used the `--allow-unauthenticated` permission, which means that the service is publicly accessible, and can be invoked without any authentication.

| Type | Permission | Description |
    | --- | --- | --- |
    | URL Access | `--allow-unauthenticated` | Make the service publicly accessible (Unauthenticated users can access it). |
    | Invoking Principal | allUsers | Allow the service to be invoked/triggered by anyone. |

By removing the `--allow-unauthenticated` permission you can use the Cloud Run default permissions to secure the service, or you can explicitly specify the `no-allow-unauthenticated` permission.

| Type | Permission | Description |
    | --- | --- | --- |
    | URL Access | `--no-allow-unauthenticated` | Secure the service with authentication (Only authenticated users can access it). |
    | Invoking Principal | none | Do not allow the service to be invoked/triggered by anyone. |

**Note:** Remember, with Google Cloud, always try to use least privilege permissions in your solution.

By making these changes, the Security team will be a lot happier with the overall design.

Click **Check my progress** to verify your performed task.

Deploy a public Cloud Run Service

## Task 3. Authenticating service requests

The team updates the application design to show how the changes will work:

The main changes are:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `629dca6ad16e3d84` | Provenance: `extracted_page`

- Remove unauthenticated public access to the *billing service*.
- Create a new service account with appropriate permissions to invoke the *billing service*.

### Update the service to require authentication

Now that you understand more about the permissions used with Cloud Run, correct the authentication permissions applied to the Billing service:

1. Delete the existing deployed service:

gcloud run services delete billing-service
2. If prompted, type **Y**, and then press **Enter**.
3. Redeploy the *billing service* with the `--no-allow-authenticated` permission:

gcloud run deploy billing-service \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --no-allow-unauthenticated

Redeploying the service means it no longer allows unauthenticated access at its service URL. In addition, the access permission to invoke the service has been removed.
4. Wait a few seconds, and then invoke the *billing service* again as before:

curl -X POST -H "Content-Type: application/json" $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 100}'

As expected, the output is a permissions error since the service now requires authentication.

### Grant permissions to the Billing Initiator service account

To invoke the *billing service* you will need an identity or service account with appropriate permissions, and bind that identity to the service.

**Note:** To enforce least-privilege IAM, the `Billing Initiator` (`billing-initiator`) service account has been pre-created in your project.

This can be done in the Google Cloud console, or with the gcloud command line interface. In this lab, you use the Google Cloud console to locate the pre-created service account and set up the new policy binding for the *billing service*.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `5b2bfdc7f4dc1122` | Provenance: `extracted_page`

1. In the Google Cloud console **Navigation menu** (), select **IAM & Admin > Service Accounts**.

You will see the pre-created `Billing Initiator` service account listed. Copy its email address (`billing-initiator@<PROJECT_ID>.iam.gserviceaccount.com`).
2. In the left-hand menu, select **IAM**.
3. Click **Grant Access**.
4. In the **New principals** field, paste the `Billing Initiator` service account email address.
5. To give the *Billing Initiator* service account permissions to invoke the *billing service*, select the **Select a role** drop-down, scroll the left side to `Cloud Run`, and then select the role `Cloud Run Invoker`.
6. Click **Save**.

The service account **Billing Initiator** now has the authorization to invoke a Cloud Run service, using an IAM policy binding on your project.

Click **Check my progress** to verify your performed task.

Create a service account

## Task 4. Invoke the service with authentication

Now that you have a service account with the appropriate permission, you can use it to invoke your Cloud Run service.

### Authenticate with gcloud

The first step is to set the service account in gcloud so it can be used to authenticate with the service.

1. In the Cloud Shell terminal menu, open a new shell in a separate tab by clicking **Add** ().

Execute the remaining commands of this task in this Cloud Shell window.
2. Get the service account identity email and save it in an environment variable:

BILLING\_INITIATOR\_EMAIL=$(gcloud iam service-accounts list --filter="Billing Initiator" --format="value(EMAIL)"); echo $BILLING\_INITIATOR\_EMAIL
3. In this Cloud Shell terminal, assign the URL of the *billing service* to an environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `b204c333ed134188` | Provenance: `extracted_page`

BILLING\_SERVICE\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service")
4. To authenticate gcloud using the service account, generate a key file:

gcloud iam service-accounts keys create key.json --iam-account=${BILLING\_INITIATOR\_EMAIL}
5. Authorize access to Cloud Run with a service account:

gcloud auth activate-service-account --key-file=key.json

### Invoke the service

1. Invoke the Cloud Run *billing service* with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 500}'
2. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
3. Click the link to the *billing-service*.
4. To view the service logs, click **Logs**.
5. Add the log filter `minBalance` to view the updated minimum balance received in the request made to the service.

Click **Check my progress** to verify your performed task.

Invoke a Cloud Run service with authentication

## Task 5. Implement least privilege

You've used a service account with the appropriate permissions to invoke a Cloud Run service that was previously accessible by anyone. But, have you used the absolute minimum privileges needed to call this specific service?

To determine if this is true, deploy a second billing service which we will assume should be accessible only by other internal private services, such as Cloud Scheduler.

Here's a diagram of this requirement:

### Deploy a second service

1. Open a third Cloud Shell terminal window or tab.
2. Create a LOCATION environment variable:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `a9dbbe0da99bfb57` | Provenance: `extracted_page`

LOCATION={{{project\_0.default\_region|REGION}}}
3. To simulate a second service, deploy the billing application image to Cloud Run:

gcloud run deploy billing-service-2 \
   --image gcr.io/qwiklabs-resources/gsp723-parking-service \
   --region $LOCATION \
   --no-allow-unauthenticated
4. Assign the URL of the new service to an environment variable:

BILLING\_SERVICE\_2\_URL=$(gcloud run services list \
   --format='value(URL)' \
   --filter="billing-service-2")

### Invoke the second service with the service account identity

1. In this third Cloud Shell terminal, authorize access to Cloud Run with the same service account:

gcloud auth activate-service-account --key-file=key.json
2. Invoke the second Cloud Run service with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_2\_URL -d '{"userid": "1234", "minBalance": 900}'

Why was this successful!? It's because when you created the service account, the Cloud Run Invoker permissions were granted to this account on the project. Because of inheritance, resources in the project such as the two Cloud Run services inherit those permissions, and as a result, the service account can be used to invoke the services.

### Restrict service account permissions

To fully implement least privilege, the service account should only be granted permissions on the service that it needs.

In this subtask, you remove the permission previously granted to the service account on the project, and then add the appropriate permissions required to invoke the original billing service.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `e6d25f6834e819f7` | Provenance: `extracted_page`

1. Switch to the first Cloud Shell terminal window.
2. In this Cloud Shell terminal, get the service account identity email and save it in an environment variable:

BILLING\_INITIATOR\_EMAIL=$(gcloud iam service-accounts list --filter="Billing Initiator" --format="value(EMAIL)"); echo $BILLING\_INITIATOR\_EMAIL
3. Remove the permission on the service account for the project:

gcloud projects remove-iam-policy-binding $GOOGLE\_CLOUD\_PROJECT \
   --member=serviceAccount:${BILLING\_INITIATOR\_EMAIL} \
   --role=roles/run.invoker \
   --condition=None
4. Add the permission to the service account on the *billing service*:

gcloud run services add-iam-policy-binding billing-service --region $LOCATION \
   --member=serviceAccount:${BILLING\_INITIATOR\_EMAIL} \
   --role=roles/run.invoker --platform managed

### Invoke the services

1. Switch back to the second Cloud Shell terminal window or tab.
2. Wait a few seconds, and then invoke the first Cloud Run *billing service* with an identity token generated from the service account:

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_URL -d '{"userid": "1234", "minBalance": 700}'

It takes a few seconds for the updated permissions to propagate, after which this invocation should be successful.

1. Switch to the third Cloud Shell terminal window.
2. Try to invoke the second Cloud Run service with an identity token generated from the same service account:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `24232a7074479cc3` | Provenance: `extracted_page`

curl -X POST -H "Content-Type: application/json" \
   -H "Authorization: Bearer $(gcloud auth print-identity-token)" \
   $BILLING\_SERVICE\_2\_URL -d '{"userid": "1234", "minBalance": 500}'
   You should now receive a permissions error indicating that the service account has only the minimum set of permissions required to invoke the first service.

Click **Check my progress** to verify your performed task.

Use least privilege to invoke a Cloud Run service

## Congratulations!

In this lab, you have seen how to reconfigure a deployed service to secure access to it, and implemented the principle of least privilege when granting permissions to access resources on Google Cloud. You:

- Deployed a service to Cloud Run.
- Used the gcloud CLI to update the service to require authentication.
- Created a service account with the required permissions to invoke the service.
- Set the minimum permissions required to invoke a specific service on Cloud Run, implementing least privilege.

Follow the [Serverless Expeditions video series](https://www.youtube.com/playlist?list=PLIivdWyY5sqJwq_pgOxcHzusWjXDVCEiX) to learn more about how to use these products within your project.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564957
ID: `947c954f07a84325` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

**Manual Last Updated November 11, 2026**
**Lab Last Tested November 11, 2026**

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `0bdbf51e9854d0ea` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964

#### Checkpoints

Public Cloud Run service

Check my progress

/ 20

Private Cloud Run service

Check my progress

/ 20

PubSub Topic

Check my progress

/ 20

Service account

Check my progress

/ 20

PubSub Subscription

Check my progress

/ 20

Public Cloud Run service

Check my progress

/ 20

Private Cloud Run service

Check my progress

/ 20

PubSub Topic

Check my progress

/ 20

Service account

Check my progress

/ 20

PubSub Subscription

Check my progress

/ 20

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Pub/Sub enables applications to take advantage of efficient message queues.
The service is compatible with a range of Google Cloud services, and in this lab, you learn how to integrate it with Cloud Run.

This lab is based on resolving a customer use case by using serverless infrastructure. The lab features three high level sections that resolve a technical problem:

- Situational Overview
- Requirements Gathering
- Developing a minimal viable product

### Objectives

In this lab, you learn to:

- Deploy microservices to Cloud Run.
- Create a Pub/Sub topic.
- Invoke a Cloud Run service from a Pub/Sub subscription.

### Prerequisites

These labs are based on intermediate knowledge of Google Cloud. While the steps required are covered in the content, it would be helpful to have familiarity with any of the following products:

- Pub/Sub
- Cloud Run

## Setup and requirements

#### Before you click the Start Lab button

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `4227a9e9b88fffa8` | Provenance: `extracted_page`

**Note: Read these instructions.**Labs are timed and you cannot pause them. The timer, which starts when you click **Start Lab**, shows how long Google Cloud resources will be made available to you.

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

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `e774a8cb20176d36` | Provenance: `extracted_page`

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

### Activate Google Cloud Shell

Google Cloud Shell is a virtual machine that is loaded with development tools. It offers a persistent 5GB home directory and runs on the Google Cloud.

Google Cloud Shell provides command-line access to your Google Cloud resources.

1. In Cloud console, on the top right toolbar, click the Open Cloud Shell button.
2. Click **Continue**.

It takes a few moments to provision and connect to the environment. When you are connected, you are already authenticated, and the project is set to your *PROJECT\_ID*. For example:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `1b022bce9afc7ae6` | Provenance: `extracted_page`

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

## Situational overview

In this lab, you will help the development team at Critter Junction investigate the use of Pub/Sub for their requirements.
The team would like to explore how to perform efficient queue processing within their applications.

### Requirements gathering

The team at Critter Junction has a public web application and several microservices built on Google Cloud.
Communication between the microservices is critical and needs a resilient form of messaging to be established between each application component.

The development team's previous attempts were unsuccessful due to the microservices needing to know a lot about each other ( [High Coupling](https://en.wikipedia.org/wiki/Coupling_(computer_programming))). In addition, if a service was temporarily unavailable, messages would be lost.

The team needs a solution that includes a level of resilience without introducing additional service dependencies (Low Coupling) into their systems. Now that you know a bit more about Critter Junction and the issues they face, try to prioritize the key criteria for a solution.

### Defining Critter Junction priorities

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `b4c7835cba6eef81` | Provenance: `extracted_page`

To ascertain the key use cases and priorities, initial discussions are held with the Critter Junction stakeholders.
The results of the discussions are shown below:

|  |  |
| --- | --- |
| **Ref** | **User Story** |
| 1 | As a lead developer, I want to ensure that messaging is resilient, so service operations will be restored without needing manual intervention. |
| 2 | As a program manager, I want services to be capable of scaling seamlessly so additional transactional load does not lead to system instability. |
| 3 | As an operations lead, I want services to be managed so staff does not need to be reassigned from important maintenance work. |

From a discussion with the team leads, the following high level tasks are defined:

|  |  |
| --- | --- |
| **Ref** | **Definition of Done** |
| 1 | Establish an asynchronous component for inter-service communication. |
| 2 | Implement the proven scalability of the solution. |
| 3 | Services must run unsupervised. |

The team at Critter Junction is keen to define a solution that can be implemented quickly. In consideration of the requirements, the development team narrows their options down to:

- Pub/Sub
- Cloud Tasks

See [Pub/Sub versus Cloud Tasks](https://cloud.google.com/pubsub/docs/tasks-vs-pubsub) to learn more.

|  |  |  |
| --- | --- | --- |
| **Product** | **Use case** | **Choice** |
| ***Pub/Sub*** | ***"Optimal for more general event data ingestion and distribution patterns where some degree of control over execution can be sacrificed."*** |  |
| Cloud Tasks | "Appropriate for use cases where a task producer needs to defer or control the execution timing of a specific webhook or remote procedure call." |  |

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `0268e04cc5e82d1c` | Provenance: `extracted_page`

After considering the requirements, the development team chooses Pub/Sub because they only require a push based distribution pattern. The following high level architecture diagram summarizes the minimal viable product (MVP) that they need to investigate.

In the proposed solution, Pub/Sub will be used to handle asynchronous messages between services.

## Task 1. Developing a minimal viable product (MVP)

Critter Junction has multiple Cloud Run services that they would like integrated with Pub/Sub.
To build an MVP, the following tasks are required:

- Deploy a producer service
- Deploy a consumer service
- Create a service account
- Create a Pub/Sub topic

### Deploy a producer service

Critter Junction specifies that the externally facing *store* service should be configured as a public endpoint, indicating these requirements:

|  |  |  |
| --- | --- | --- |
| **Type** | **Permission** | **Description** |
| URL Access | --allow-unauthenticated | Make the service PUBLIC (Unauthenticated users can see it). |
| Invoke Permission | allUsers | Allow the service be invoked/triggered by anyone. |

The producer *store* service accepts public internet based connections for *purchase orders*.
To do this, the service must not require authentication and must be able to be triggered by anyone.

Information collected by this service will be passed to the backend consumer services.

Configure and deploy the **store** service on Cloud Run. Execute the following commands in Cloud Shell.

**Note:** The Cloud Run, Pub/Sub, and IAM APIs are pre-enabled in this lab environment.

1. Create a LOCATION environment variable:

LOCATION={{{project\_0.default\_region|REGION}}}
2. Set the compute region:

gcloud config set compute/region $LOCATION
3. Deploy the **store** service:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `62880100fb4e2c2b` | Provenance: `extracted_page`

gcloud run deploy store-service \
--image gcr.io/qwiklabs-resources/gsp724-store-service \
--region $LOCATION \
--allow-unauthenticated

Click *Check my progress* to verify the objective.
Deploy the Cloud Run store service

Once the store service is deployed, the store service is publicly accessible over the internet.

### Deploy a consumer service

The development team also needs to configure the *order* service that can be accessed at a private endpoint.
Unlike the **store** service, the **order** service is not meant to be publicly accessible over the internet, and should only be invoked by an account with the appropriate permissions.

For Cloud Run based services, this can be achieved by using the following settings:

|  |  |  |
| --- | --- | --- |
| **Type** | **Permission** | **Description** |
| URL Access | --no-allow-unauthenticated | Make the service PRIVATE (Only authenticated users can see it). |
| Invoke Role/Permission | Cloud Run Invoker | Only allow the service to be invoked by an account with the Cloud Run Invoker role. |

Configure and deploy the **order service**:

gcloud run deploy order-service \
--image gcr.io/qwiklabs-resources/gsp724-order-service \
--region $LOCATION \
--no-allow-unauthenticated

Click *Check my progress* to verify the objective.
Deploy the Cloud Run order service

Now only authenticated accounts can access and invoke the service.

## Pub/Sub overview

Pub/Sub is an asynchronous messaging service that decouples services that produce events from services that consume and process events.

Pub/Sub core concepts:

- Topic
- Subscription
- Message
- Message attribute

Pub/Sub requires a couple of options to be completed prior to successful deployment.
In the Google Cloud console, Pub/Sub can be accessed under the Big Data menu option.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `4e1470a5d0ba5789` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Field** | **Description** |
| Topic | A named resource to which messages are sent by publishers. |
| Subscription | A named resource representing the stream of messages from a single, specific topic, to be delivered to the subscribing application. For more details about subscriptions and message delivery semantics, see the [Subscriber Guide](https://cloud.google.com/pubsub/subscriber). |
| Message | The combination of data and (optional) attributes that a publisher sends to a topic and is eventually delivered to subscribers. |
| Message attribute | A key-value pair that a publisher can define for a message. For example, key ***iana.org/language\_tag*** and value **en** could be added to messages to mark them as readable by an English-speaking subscriber. |

Pub/Sub can be used in a wide variety of use cases, the most common of which are listed below:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `31dbdca4dfc3590b` | Provenance: `extracted_page`

|  |  |
| --- | --- |
| **Use Case** | **Example** |
| Balancing workloads in network clusters | For example, a large queue of tasks can be efficiently distributed among multiple workers, such as Compute Engine instances. |
| Implementing asynchronous workflows | For example, an order processing application can place an order on a topic, from which it can be processed by one or more workers. |
| Distributing event notifications | For example, a service that accepts user signups can send notifications whenever a new user registers, and downstream services can subscribe to receive notifications of the event. |
| Refreshing distributed caches | For example, an application can publish invalidation events to update the IDs of objects that have changed. |
| Logging to multiple systems | For example, a Google Compute Engine instance can write logs to the monitoring system, to a database for later querying, and so on. |
| Data streaming from various processes or devices | For example, a residential sensor can stream data to backend servers hosted in the cloud. |
| Reliability improvement | For example, a single-zone Compute Engine service can operate in additional zones by subscribing to a common topic, to recover from failures in a zone or region. |

## Task 2. Deploying Pub/Sub

Now that the producer (`store service`) and consumer (`order service`) services have been successfully deployed, you can focus on the main features of Pub/Sub. Using Pub/Sub requires two activities:

- Create a Topic
- Create a Subscription

### Create a Topic

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `c319e1307e243b11` | Provenance: `extracted_page`

When an asynchronous (push) event is created on a topic, applications that subscribe to the topic will be able to process the associated messages.
[Push event processing with Pub/Sub](http://cloud.google.com/run/docs/events/pubsub-push) provides a scalable way to handle messaging on Google Cloud.

The new Pub/Sub Topic will have following values.

|  |  |
| --- | --- |
| **Field** | **Value** |
| Name | ORDER\_PLACED |
| Encryption | Google-managed key |

1. Create a Topic in Pub/Sub:

gcloud pubsub topics create ORDER\_PLACED
**Note:** Messages that are sent using Pub/Sub are encoded as base64 on transmission, and need to be decoded on receipt.

Click *Check my progress* to verify the objective.
Create a Pub/Sub Topic

By creating the Pub/Sub Topic, messages can now be independently stored and delivered in a resilient manner.

You'll create a subscription in a subsequent task.

## Task 3. Creating a service account

To deliver a Pub/Sub message to a Cloud Run service, you need a Pub/Sub subscription. The subscription must be able to invoke the service using a service account with the appropriate permissions. In this lab, the consumer **order** service will be invoked by a subscription using the service account.

To achieve this functionality, the following activities are required:

- Create a Service Account
- Bind the Invoker Role permissions to the service account

### Verify the service account

**Note:** For least-privilege security, the `pubsub-cloud-run-invoker` (**Order Initiator**) service account is pre-created in this lab environment with scoped permissions.

1. Confirm that the service account is available:

gcloud iam service-accounts list --filter="Order Initiator"

Click *Check my progress* to verify the objective.

Create a Service Account

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `131dcea099a07a3d` | Provenance: `extracted_page`

At this point, the **Order Initiator** service account is available. However, it does not have a role or permissions assigned.
To assign it IAM permissions, you need to apply or bind role permissions to the service account.

### Bind role permissions

To bind permissions to an account that is used to invoke a service on Cloud Run, you need the following information:

|  |  |
| --- | --- |
| **Category** | **Description** |
| Service Name | The name of the deployed service to be invoked. |
| Member | The account to bestow the role permissions. |
| Region | The region in which the service is deployed. |
| Platform | The platform type (Cloud Run Managed, Cloud Run for Anthos, or Cloud Run for VMWare) |

- Bind the service account with the role `Cloud Run Invoker` on the **order service**:

gcloud run services add-iam-policy-binding order-service --region $LOCATION \
  --member=serviceAccount:pubsub-cloud-run-invoker@$GOOGLE\_CLOUD\_PROJECT.iam.gserviceaccount.com \
  --role=roles/run.invoker --platform managed

The new service account has now been given permissions to invoke a Cloud Run service.

## Task 4. Create a Pub/Sub subscription

In this task, you create the Pub/Sub subscription and configure it to use the new service account.

1. Create an environment variable to store the endpoint of the **order service**:

ORDER\_SERVICE\_URL=$(gcloud run services describe order-service \
   --region $LOCATION \
   --format="value(status.address.url)")
2. Create a subscription and bind it to the **order service**:

gcloud pubsub subscriptions create order-service-sub \
   --topic ORDER\_PLACED \
   --push-endpoint=$ORDER\_SERVICE\_URL \
   --push-auth-service-account=pubsub-cloud-run-invoker@$GOOGLE\_CLOUD\_PROJECT.iam.gserviceaccount.com

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `98b01db8abe78794` | Provenance: `extracted_page`

Click *Check my progress* to verify the objective.
Create a subscription

## Task 5. Testing the application

To test the application, send a sample JSON payload to the store service.

1. Create a file called `test.json` with the following content. You can use your choice of editor such as `nano`, `vi`, or the Cloud Shell editor.

{
   "billing\_address": {
   "name": "Kylie Scull",
   "address": "6471 Front Street",
   "city": "Mountain View",
   "state\_province": "CA",
   "postal\_code": "94043",
   "country": "US"
   },
   "shipping\_address": {
   "name": "Kylie Scull",
   "address": "9902 Cambridge Grove",
   "city": "Martinville",
   "state\_province": "BC",
   "postal\_code": "V1A",
   "country": "Canada"
   },
   "items": [
   {
   "id": "RW134",
   "quantity": 1,
   "sub-total": 12.95
   },
   {
   "id": "IB541",
   "quantity": 2,
   "sub-total": 24.5
   }
   ]
   }
2. Create an environment variable to store the endpoint of the **store service**:

STORE\_SERVICE\_URL=$(gcloud run services describe store-service \
   --region $LOCATION \
   --format="value(status.address.url)")
3. To test communication between the microservices and generate an order ID, post a message to the **store service**:

curl -X POST -H "Content-Type: application/json" -d @test.json $STORE\_SERVICE\_URL

The output of the command indicates that an order had been successfully created, and should be similar to:

{"status":"success","order\_id":"6pa5mmh"}

### Store service

The *store service* (public endpoint) uses Pub/Sub to transmit information to the **order service** (private endpoint).

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `f9adfc8483f4c32e` | Provenance: `extracted_page`

1. In the Google Cloud console **Navigation menu** (), click **Cloud Run**.
2. Click the link to the **store-service**.
3. To view the service logs, click **Logs**. Check the store service logs to view the order ID that was generated.
4. Add the log filter `ORDER ID` to see the ID generated by the *store service*.

### Order service

The **order service** receives a message from the **store service** passed with Pub/Sub.

1. Check the order service logs to confirm that the JSON data was successfully transferred.
2. Add the log filter `Order Placed` to see the generated order ID that was passed to the **order service**.

Critter Junction have now updated their solution to take advantage of Pub/Sub.
The following high level architecture diagram summaries the solution deployed.

You have successfully deployed Pub/Sub on Google Cloud to asynchronously communicate between Cloud Run services.

## Congratulations!

In this lab, you learned how to integrate Cloud Run services with Pub/Sub in your Google Cloud infrastructure.
You learned how to:

- Deploy services to Cloud Run
- Create a Service Account with the appropriate role and permissions
- Define a Pub/Sub Topic
- Bind a Pub/Sub Subscription to a Service Account

### Next steps / Learn more

Follow the [Serverless Expeditions video series](https://www.youtube.com/watch?v=s2TIWIzCftM&list=PLIivdWyY5sqJwq_pgOxcHzusWjXDVCEiX) to learn more about how to use these products within your project.

- [Cloud Run](https://cloud.google.com/run)
- [Cloud Tasks](https://cloud.google.com/tasks)
- [Cloud Functions](https://cloud.google.com/functions)

**Manual Last Updated November 11, 2026**

**Lab Last Tested November 11, 2026**

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910672/labs/564964
ID: `d8222e4cbe184e8c` | Provenance: `extracted_page`

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `322c3b0842343bb4` | Provenance: `extracted_page`

# Overview

Origen: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123

#### Checkpoints

Enable the Agent Platform API.

Check my progress

/ 5

Application is developed with Story tab.

Check my progress

/ 5

Application marketing campaign tab is developed.

Check my progress

/ 10

Application video playground with video description tab is developed.

Check my progress

/ 10

Video playground with video highlights tab is developed.

Check my progress

/ 10

Video playground with video geolocation tab is developed.

Check my progress

/ 10

Application image playground with furniture recommendation tab is developed.

Check my progress

/ 10

Image playground with oven instructions tab is developed.

Check my progress

/ 10

Image playground with ER diagrams tab is developed

Check my progress

/ 10

Image playground with math reasoning tab is developed.

Check my progress

/ 10

Application is deployed to Cloud Run.

Check my progress

/ 10

Enable the Agent Platform API.

Check my progress

/ 5

Application is developed with Story tab.

Check my progress

/ 5

Application marketing campaign tab is developed.

Check my progress

/ 10

Application video playground with video description tab is developed.

Check my progress

/ 10

Video playground with video highlights tab is developed.

Check my progress

/ 10

Video playground with video geolocation tab is developed.

Check my progress

/ 10

Application image playground with furniture recommendation tab is developed.

Check my progress

/ 10

Image playground with oven instructions tab is developed.

Check my progress

/ 10

Image playground with ER diagrams tab is developed

Check my progress

/ 10

Image playground with math reasoning tab is developed.

Check my progress

/ 10

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `db33b79b538837b2` | Provenance: `extracted_page`

Application is deployed to Cloud Run.

Check my progress

/ 10

This lab may incorporate AI tools to support your learning.

This content is not yet optimized for mobile devices.

For the best experience, please visit us on a desktop computer using a link sent by email.

## Overview

Gemini is a family of generative AI models from Google that is designed for multimodal use cases. The Gemini API offers different models that are optimized for specific use cases. The Gemini Pro model is a powerful model with maximum response accuracy and performance, while the Gemini Flash model is multimodal with low latency and enhanced performance. The Gemini Flash-lite model is optimized for cost efficiency and low latency. To find out more about these model variants, view the [documentation](https://ai.google.dev/gemini-api/docs/models#model-variations).

On Google Cloud, the **Gemini API in Agent Platform** provides a unified interface for interacting with Gemini models. The API supports multimodal prompts (audio, image, video, text) as input, and generate output text, images, and audio.

Agent Platform is a machine learning (ML) platform that lets you train and deploy ML models and AI applications, and customize large language models (LLMs) for use in your AI-powered applications. Agent Platform supports enterprise security, safety, privacy and data governance and compliance. To learn more about Agent Platform, view the link in the **Next Steps** section at the end of the lab.

In this lab, you use the Gen AI SDK for Python to call the Gemini API.

## Objectives

In this lab, you learn how to perform the following tasks:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `a5882a52adf5e6ca` | Provenance: `extracted_page`

- Develop a Python app using the Streamlit framework.
- Install the Gen AI SDK for Python.
- Develop code to interact with the  model using the Gemini API in Agent Platform.
- Containerize your application, and deploy and test it on Cloud Run.

## Setup

For each lab, you get a new Google Cloud project and set of resources for a fixed time at no cost.

1. Sign in to Google Skills using an **incognito window**.
2. Note the lab's access time (for example, `1:15:00`), and make sure you can finish within that time.  
   There is no pause feature. You can restart if needed, but you have to start at the beginning.
3. When ready, click **Start lab**.
4. Note your lab credentials (**Username** and **Password**). You will use them to sign in to the Google Cloud Console.
5. Click **Open Google Console**.
6. Click **Use another account** and copy/paste credentials for **this** lab into the prompts.  
   If you use other credentials, you'll receive errors or **incur charges**.
7. Accept the terms and skip the recovery resource page.

**Note:** Do not click **End Lab** unless you have finished the lab or want to restart it. This clears your work and removes the project.

### Activate Cloud Shell

Cloud Shell is a virtual machine that contains development tools. It offers a persistent 5-GB home directory and runs on Google Cloud. Cloud Shell provides command-line access to your Google Cloud resources. `gcloud` is the command-line tool for Google Cloud. It comes pre-installed on Cloud Shell and supports tab completion.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `e37b64ee6ec653b1` | Provenance: `extracted_page`

1. Click the **Activate Cloud Shell** button () at the top right of the console.
2. Click **Continue**.  
   It takes a few moments to provision and connect to the environment. When you are connected, you are also authenticated, and the project is set to your *PROJECT\_ID*.

#### Sample commands

- List the active account name:

gcloud auth list

(Output)

Credentialed accounts:
- <myaccount>@<mydomain>.com (active)

(Example output)

Credentialed accounts:
- google1623327\_student@qwiklabs.net

- List the project ID:

gcloud config list project

(Output)

[core]
project = <project\_ID>

(Example output)

[core]
project = qwiklabs-gcp-44776a13dea667a6

**Note:** Full documentation of **gcloud** is available in the [gcloud CLI overview guide](https://cloud.google.com/sdk/gcloud).

## Task 1. Configure your environment and project

### Configure your environment

1. Sign in to the Google Cloud console with your lab credentials, and open the **Cloud Shell** terminal window.
2. To set your project ID and region environment variables, in Cloud Shell, run the following commands:

export GOOGLE\_CLOUD\_PROJECT={{{project\_0.project\_id|set at lab start}}}
   export GOOGLE\_CLOUD\_LOCATION=global
   export GOOGLE\_GENAI\_USE\_VERTEXAI=True
   echo "GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT}"
   echo "GOOGLE\_CLOUD\_LOCATION=${GOOGLE\_CLOUD\_LOCATION}"
3. To use Agent Platform in your project, enable the relevant API:

gcloud services enable aiplatform.googleapis.com
   **Note:** Before checking your progress, wait for a few seconds for the API to be enabled.

To verify the objective, click **Check my progress**.
API is enabled.

## Task 2. Set up the application environment

In this task, you set up a Python virtual environment and install the application dependencies.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `039e4a0fa34a0ddb` | Provenance: `extracted_page`

### Confirm that Cloud Shell is authorized

1. To confirm that Cloud Shell is authorized, in Cloud Shell, run the following command:

gcloud auth list
2. If you're asked to authorize Cloud Shell, click **Authorize**.

### Create the app directory

- To create the app directory, run the following command:

mkdir -p ~/gemini-app && cd ~/gemini-app

The application files are created in the `~/gemini-app` directory. This directory will contain the Python application source files, dependencies, and a Docker file which we will use later in this lab.

### Set up a Python virtual environment

Create a virtual environment on top of the existing Python installation, so that any packages installed in this environment are isolated from the packages in the base environment. When used from within a virtual environment, installation tools such as `pip` will install Python packages into the virtual environment.

1. To create the Python virtual environment, from within the `gemini-app` folder, run the command:

python3 -m venv gemini-streamlit
   The `venv` module creates a lightweight virtual environment, with its own independent set of Python packages.
2. Activate the Python virtual environment:

source gemini-streamlit/bin/activate
3. Install the setuptools package:

pip install --upgrade setuptools==69.5.1

### Install application dependencies

A Python requirements file is a simple text file that lists the dependencies required by your project. To start, there are three modules we need in our requirements file.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `7fecc2086b7f2d85` | Provenance: `extracted_page`

Our app is written using [Streamlit](https://streamlit.io), an open-source Python library that is used to create web apps for machine learning and data science. The app uses the Gen AI SDK for Python library to interact with the Gemini API and models. [Cloud Logging](https://cloud.google.com/logging) is used to log information from our application.

1. To create the **requirements** file, run the following command:

cat > ~/gemini-app/requirements.txt <<EOF
   streamlit
   google-genai
   google-cloud-logging==3.6.0
   EOF
2. Install the application dependencies:

pip install -r requirements.txt

[pip](https://pypi.org/project/pip) is the package installer for Python.

Wait until all the packages are installed before continuing to the next task.

## Task 3. Develop the app

The app source code will be written in mutliple .py source files. Let's start with the main entry point in `app.py`.

### Write the main app entry point

1. To create the `app.py` entry point code, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `5f7a1d717f6e0be9` | Provenance: `extracted_page`

cat > ~/gemini-app/app.py <<EOF
   import os
   import streamlit as st
   from google import genai
   from google.genai.types import HttpOptions
   import logging
   from google.cloud import logging as cloud\_logging
   # configure logging
   logging.basicConfig(level=logging.INFO)
   # attach a Cloud Logging handler to the root logger
   log\_client = cloud\_logging.Client()
   log\_client.setup\_logging()
   @st.cache\_resource
   def init\_client():
   client = genai.Client(
   vertexai=True,
   project=os.environ["GOOGLE\_CLOUD\_PROJECT"],
   location="global",
   http\_options=HttpOptions(api\_version="v1"),
   )
   return client
   # Initialize the app UI and gemini client
   st.header("Gemini API in Agent Platform", divider="rainbow")
   tab1, tab2, tab3, tab4 = st.tabs(["Story", "Marketing Campaign", "Video Playground", "Image Playground"])
   # Initialize the Gemini client
   client = init\_client()
   # Render story tab
   from app\_tab1 import render\_story\_tab
   with tab1:
   render\_story\_tab(client)
   EOF
2. View the contents of the `app.py` file:

cat ~/gemini-app/app.py

The app uses `streamlit` to create a number of tabs in the UI. In this initial version of the app, we build the first tab, **Story**, that contains functionality to generate a story, and then incrementally build the other tabs in subsequent tasks in the lab.

The app first configures the logging client to log messages to Cloud Logging. It then creates 4 tabs in the UI named **Story**, **Marketing Campaign**, **Image Playground**, and **Video Playground**.
   The app then initializes the gen AI client which will be used to prompt the Gemini model and generate model responses.
   The `render_tab1()` function creates the UI for the **Story** tab in the app's UI.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `561843c6d7c1d813` | Provenance: `extracted_page`

### Develop tab1 - Story

1. To write code that renders the **Story** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `295eb3e42f87ba2d` | Provenance: `extracted_page`

cat > ~/gemini-app/app\_tab1.py <<EOF
   import streamlit as st
   from google import genai
   from google.genai import types
   from response\_utils import \*
   import logging
   # create the model prompt based on user input.
   def generate\_prompt():
   # Story character input
   character\_name = st.text\_input("Enter character name: \n\n",key="character\_name",value="Mittens")
   character\_type = st.text\_input("What type of character is it? \n\n",key="character\_type",value="Cat")
   character\_persona = st.text\_input("What personality does the character have? \n\n",
   key="character\_persona",value="Mitten is a very friendly cat.")
   character\_location = st.text\_input("Where does the character live? \n\n",key="character\_location",value="Andromeda Galaxy")
   # Story length and premise
   length\_of\_story = st.radio("Select the length of the story: \n\n",["Short","Long"],key="length\_of\_story",horizontal=True)
   story\_premise = st.multiselect("What is the story premise? (can select multiple) \n\n",["Love","Adventure","Mystery","Horror","Comedy","Sci-Fi","Fantasy","Thriller"],key="story\_premise",default=["Love","Adventure"])
   creative\_control = st.radio("Select the creativity level: \n\n",["Low","High"],key="creative\_control",horizontal=True)
   if creative\_control == "Low":
   temperature = 0.30
   else:
   temperature = 0.95
   prompt = f"""Write a {length\_of\_story} story based on the following premise: \n
   character\_name: {character\_name} \n
   character\_type: {character\_type} \n
   character\_persona: {character\_persona} \n
   character\_location: {character\_location} \n
   story\_premise: {",".join(story\_premise)} \n
   If the story is "short", then make sure to have 1 chapter or else if it is "long" then 2 chapters.
   Important

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `6da556aa80b86661` | Provenance: `extracted_page`

point is that each chapter should be generated based on the premise given above.
   First start by giving the book introduction, chapter introductions and then each chapter. It should also have a proper ending.
   The book should have a prologue and an epilogue.
   """
   return temperature, prompt
   # function to render the story tab, and call the model, and display the model prompt and response.
   def render\_story\_tab (client: genai.Client):
   st.subheader("Generate a story")
   temperature, prompt = generate\_prompt()
   config = types.GenerateContentConfig(
   temperature=temperature,
   max\_output\_tokens=4096,
   )
   generate\_t2t = st.button("Generate my story", key="generate\_t2t")
   if generate\_t2t and prompt:
   # st.write(prompt)
   with st.spinner("Generating your story using Gemini..."):
   first\_tab1, first\_tab2 = st.tabs(["Story response", "Prompt"])
   with first\_tab1:
   response = get\_gemini\_response(client, prompt, config)
   if response:
   st.write("Your story:")
   st.write(response)
   logging.info(response)
   with first\_tab2:
   st.text(prompt)
   EOF
2. View the contents of the `app_tab1.py` file:

cat ~/gemini-app/app\_tab1.py

The `render_story_tab` function generates the UI controls in the tab by invoking functions to render the text input fields, and other options.

The `generate_prompt` function generates the text prompt that is supplied to the Gemini API. The prompt string is created by concatenating user entered values in the tab UI for the character of the story, and options such as the story length (short, long), creativity level (low, high), and the story premise.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `681f3ad91cbaae9a` | Provenance: `extracted_page`

The function also returns a `temperature` value based on the selected creativity level of the story. This value is supplied as the `temperature` configuration parameter to the model, which controls the randomness of the model's predictions. The `max_output_tokens` configuration parameter specifies the maximum number of output tokens to generate per message.

To generate the model response, a button is created in the tab UI. When the button is clicked, the `get_gemini_response()` function is invoked, which we will code in the next step in the lab.

### Develop response\_utils

The `response_utils.py` file contains functions to generate the model's responses.

1. To develop code that generates the model's text response, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `fab7d1eac1913c54` | Provenance: `extracted_page`

cat > ~/gemini-app/response\_utils.py <<EOF
   from google import genai
   from google.genai import types
   def get\_gemini\_response(client: genai.Client,
   prompt,
   config: types.GenerateContentConfig):
   # Add safety settings to the configuration
   config.safety\_settings=[
   types.SafetySetting(category='HARM\_CATEGORY\_HARASSMENT',threshold='BLOCK\_ONLY\_HIGH'),
   types.SafetySetting(category='HARM\_CATEGORY\_HATE\_SPEECH',threshold='BLOCK\_ONLY\_HIGH'),
   types.SafetySetting(category='HARM\_CATEGORY\_SEXUALLY\_EXPLICIT',threshold='BLOCK\_ONLY\_HIGH'),
   types.SafetySetting(category='HARM\_CATEGORY\_DANGEROUS\_CONTENT',threshold='BLOCK\_ONLY\_HIGH')
   ]
   final\_response = []
   # Generate content in a streaming format so that the model output is streamed back in chunks.
   for chunk in client.models.generate\_content\_stream(
   model="{{{project\_0.startup\_script.gemini\_flash\_model\_id | model\_id | disablehighlight }}}",
   contents=prompt,
   config=config
   ):
   try:
   final\_response.append(chunk.text)
   except IndexError:
   final\_response.append("")
   continue
   return " ".join(final\_response)
   EOF
2. View the contents of the `response_utils.py` file:

cat ~/gemini-app/response\_utils.py

The `get_gemini_response()` function uses the `client.models.generate_content_stream()` method from the gen AI SDK to stream the generated response using the prompt that is passed to the method.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `4121adae7bfb47e9` | Provenance: `extracted_page`

A `safety_settings` array is set on the config object to control the model response by blocking unsafe content. The sample code in this lab uses safety setting values that instructs the model to block only high levels of harmful content generated, and then adjust these settings appropriately for your app. To learn more, view the [safety settings documentation](https://ai.google.dev/docs/safety_setting_gemini).

## Task 4. Run and test the app locally

In this task, you run the app locally using `streamlit`, and test the app functionality.

### Run the app

1. To run the app locally, in Cloud Shell, execute the command:

streamlit run app.py \
   --browser.serverAddress=localhost \
   --server.enableCORS=false \
   --server.enableXsrfProtection=false \
   --server.port 8080

The app starts and you are provided a URL to access the app.
2. To launch the app home page in your browser, click **web preview** in the Cloud Shell menubar, and then click **Preview on port 8080**.

You can also copy and paste the app URL in a separate browser tab to access the app.

### Test the app - Story tab

Generate a story by providing your input, view the prompt, and view the response generated by the Gemini model.

1. To generate a story, in the **Story** tab, leave the default settings, and then click **Generate my story**.
2. Wait for the response to be generated, and then click the **Story response** tab.
3. To view the prompt that was used to generate the response, click the **Prompt** tab.

If you receive a 429 RESOURCE\_EXHAUSTED error, please wait a few minutes before trying again.

To verify the objective, click **Check my progress**.
Application is developed with the Story tab.

## Task 5. Generate a marketing campaign

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `52f1ed01f276b9c5` | Provenance: `extracted_page`

In this task, you use the  model to generate a marketing campaign for a company. You develop the code that generates a second tab in your app.

### Develop tab2 - Marketing Campaign

1. Open a second terminal window in Cloud Shell by clicking **+** in the Cloud Shell menu bar.
2. To write code that renders the **Marketing Campaign** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `1ff6a47274e05cdb` | Provenance: `extracted_page`

cat > ~/gemini-app/app\_tab2.py <<EOF
   import streamlit as st
   from google import genai
   from google.genai import types
   from response\_utils import \*
   import logging
   # create the model prompt based on user input.
   def generate\_prompt():
   product\_name = st.text\_input("What is the name of the product? \n\n",key="product\_name",value="ZomZoo")
   product\_category = st.radio("Select your product category: \n\n",["Clothing","Electronics","Food","Health & Beauty","Home & Garden"],key="product\_category",horizontal=True)
   st.write("Select your target audience: ")
   target\_audience\_age = st.radio("Target age: \n\n",["18-24","25-34","35-44","45-54","55-64","65+"],key="target\_audience\_age",horizontal=True)
   # target\_audience\_gender = st.radio("Target gender: \n\n",["male","female","trans","non-binary","others"],key="target\_audience\_gender",horizontal=True)
   target\_audience\_location = st.radio("Target location: \n\n",["Urban", "Suburban","Rural"],key="target\_audience\_location",horizontal=True)
   st.write("Select your marketing campaign goal: ")
   campaign\_goal = st.multiselect("Select your marketing campaign goal: \n\n",["Increase brand awareness","Generate leads","Drive sales","Improve brand sentiment"],key="campaign\_goal",default=["Increase brand awareness","Generate leads"])
   if campaign\_goal is None:
   campaign\_goal = ["Increase brand awareness","Generate leads"]
   brand\_voice = st.radio("Select your brand voice: \n\n",["Formal","Informal","Serious","Humorous"],key="brand\_voice",horizontal=True)
   estimated\_budget = st.radio("Select your estimated budget ($): \n\n",["1,000-5,000","5,000-10,000","10,000-20,000","20,000+"],key="estimated\_budget",horizontal=True)
   prompt = f"""Generate a marketing campaign for

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `69e2ca20901c7da3` | Provenance: `extracted_page`

{product\_name}, a {product\_category} designed for the age group: {target\_audience\_age}.
   The target location is this: {target\_audience\_location}.
   Aim to primarily achieve {campaign\_goal}.
   Emphasize the product's unique selling proposition while using a {brand\_voice} tone of voice.
   Allocate the total budget of {estimated\_budget}.
   With these inputs, make sure to follow following guidelines and generate the marketing campaign with proper headlines: \n
   - Briefly describe the company, its values, mission, and target audience.
   - Highlight any relevant brand guidelines or messaging frameworks.
   - Provide a concise overview of the campaign's objectives and goals.
   - Briefly explain the product or service being promoted.
   - Define your ideal customer with clear demographics, psychographics, and behavioral insights.
   - Understand their needs, wants, motivations, and pain points.
   - Clearly articulate the desired outcomes for the campaign.
   - Use SMART goals (Specific, Measurable, Achievable, Relevant, and Time-bound) for clarity.
   - Define key performance indicators (KPIs) to track progress and success.
   - Specify the primary and secondary goals of the campaign.
   - Examples include brand awareness, lead generation, sales growth, or website traffic.
   - Clearly define what differentiates your product or service from competitors.
   - Emphasize the value proposition and unique benefits offered to the target audience.
   - Define the desired tone and personality of the campaign messaging.
   - Identify the specific channels you will use to reach your target audience.
   - Clearly state the desired action you want the audience to take.
   - Make it specific, compelling, and easy to understand.
   - Identify and analyze your key

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `48098c9b21b581b3` | Provenance: `extracted_page`

competitors in the market.
   - Understand their strengths and weaknesses, target audience, and marketing strategies.
   - Develop a differentiation strategy to stand out from the competition.
   - Define how you will track the success of the campaign.
   - Use relevant KPIs to measure performance and return on investment (ROI).
   Provide bullet points and headlines for the marketing campaign. Do not produce any empty lines. Be very succinct and to the point.
   """
   return prompt
   # function to render the marketing campaign tab, call the model, and display the model prompt and response.
   def render\_mktg\_campaign\_tab (client: genai.Client):
   st.subheader("Generate a marketing campaign")
   prompt = generate\_prompt()
   config = types.GenerateContentConfig(
   temperature=0.8,
   max\_output\_tokens=4096,
   )
   generate\_t2m = st.button("Generate campaign", key="generate\_t2m")
   if generate\_t2m and prompt:
   # st.write(prompt)
   with st.spinner("Generating a marketing campaign using Gemini..."):
   first\_tab1, first\_tab2 = st.tabs(["Campaign response", "Prompt"])
   with first\_tab1:
   response = get\_gemini\_response(client, prompt, config)
   if response:
   st.write("Marketing campaign:")
   st.write(response)
   logging.info(response)
   with first\_tab2:
   st.text(prompt)
   EOF

### Modify the main app entry point

- To add UI content for **tab2 (Marketing Campaign)** to the app, run the following command:

cat >> ~/gemini-app/app.py <<EOF
  # Render marketing campaign tab
  from app\_tab2 import render\_mktg\_campaign\_tab
  with tab2:
  render\_mktg\_campaign\_tab(client)
  EOF

### Test the app - Marketing campaign tab

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `579c4149b0d539a1` | Provenance: `extracted_page`

Generate a marketing campaign by providing your input, view the prompt, and view the response generated by the Gemini model.

1. Click **Always rerun** in the top-right corner to reload and apply the changes in the app preview, then refresh your browser tab or window to view the updated app UI.
2. To generate a marketing campaign, in the **Marketing campaign** tab, leave the default settings, and then click **Generate campaign**.
3. Wait for the response to be generated, and then click the **Campaign response** tab.
4. To view the prompt that was used to generate the response, click the **Prompt** tab.
5. Optionally, repeat the steps above to generate marketing campaigns with different values of the parameters such as the product category, target audience, location, and campaign goals.

To verify the objective, click **Check my progress**.
Application marketing campaign tab is developed.

## Task 6. Generate the video playground

In this task, you use the  model to process videos and generate information from the videos that are supplied to the model.

### Develop tab3 - Video Playground

The  model can also provide the description of what is going on in a video. In this subtask, you implement the code for the **Video Playground** tab, and the code to interact with the model to generate the description of a video.

1. To write code that renders the **Video Playground** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `5534195bd727f4b7` | Provenance: `extracted_page`

cat > ~/gemini-app/app\_tab3.py <<EOF
   import streamlit as st
   from google import genai
   from google.genai import types
   from response\_utils import \*
   import logging
   # render the Video Playground tab with multiple child tabs
   def render\_video\_playground\_tab(client: genai.Client):
   video\_desc, video\_highlights, video\_geoloc = st.tabs(["Video description", "Video highlights", "Video geolocation"])
   config = types.GenerateContentConfig(
   temperature=0.1,
   max\_output\_tokens=4096,
   )
   with video\_desc:
   video\_desc\_uri = "gs://cloud-training/OCBL447/gemini-app/videos/mediterraneansea.mp4"
   video\_desc\_url = "https://storage.googleapis.com/"+video\_desc\_uri.split("gs://")[1]
   video\_desc\_vid = types.Part.from\_uri(file\_uri=video\_desc\_uri, mime\_type='video/mp4')
   st.video(video\_desc\_url)
   st.write("Generate a description of the video.")
   prompt = """Describe what is happening in the video and answer the following questions: \n
   - What am I looking at?
   - Where should I go to see it?
   - What are other top 5 places in the world that look like this?
   """
   tab1, tab2 = st.tabs(["Response", "Prompt"])
   video\_desc\_description = st.button("Generate video description", key="video\_desc\_description")
   with tab1:
   if video\_desc\_description and prompt:
   with st.spinner("Generating video description"):
   response = get\_gemini\_response(client, [prompt, video\_desc\_vid], config)
   st.markdown(response)
   logging.info(response)
   with tab2:
   st.write("Prompt used:")
   st.write(prompt,"\n","{video\_data}")
   EOF
2. View the contents of the `app_tab3.py` file:

cat ~/gemini-app/app\_tab3.py

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `9621a59a9d4489a5` | Provenance: `extracted_page`

The `render_video_playground_tab` function builds the UI that enables the app user to interact with the Gemini model. It creates a set of tabs: "Video description", "Video highlights", "Video geolocation" in the UI. You write the code for the remaining tabs in subsequent tasks in this lab.

The `Video description` tab uses a prompt along with the video to generate a description of the video, and to identify other places that look similar to the place in the video.

### Modify the main app entry point

- To add UI content for **tab3 (Video Playgroud)** to the app, run the following command:

cat >> ~/gemini-app/app.py <<EOF
  # Render video playground tab
  from app\_tab3 import render\_video\_playground\_tab
  with tab3:
  render\_video\_playground\_tab(client)
  EOF

### Test the app - Video Playground tab

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.
2. Click **Video Playground**, and then click **Video description**.
3. The tab displays the video of a place. Click to play the video.

Wait until the video finishes playing before continuing to the next step.
4. Click **Generate video description**.

If you receive this error: **google.api\_core.exceptions.FailedPrecondition: 400 Service agents are being provisioned (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>). Service agents are needed to read the Cloud Storage file provided. So please try again in a few minutes.**, wait for a few minutes, and then click **Generate video description** again.
5. View the response from the model.

The response contains a description of the place, and 5 other places that look similar.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `470b4050eb68c954` | Provenance: `extracted_page`

To verify the objective, click **Check my progress**.
Application video playground with the video description tab is developed.

## Task 7. Generate video highlights

In this task, you use the  model to generate highlights from a video that include information about the objects, people, and context shown in the video.

### Update the Image Playground tab - Video highlights

- To implement code for the **Video highlights** tab in the **Video Playground** tab in the app's UI, run the following command in Cloud Shell:

cat >> ~/gemini-app/app\_tab3.py <<EOF
  with video\_highlights:
  video\_highlights\_uri = "gs://cloud-training/OCBL447/gemini-app/videos/pixel8.mp4"
  video\_highlights\_url = "https://storage.googleapis.com/"+video\_highlights\_uri.split("gs://")[1]
  video\_highlights\_vid = types.Part.from\_uri(file\_uri=video\_highlights\_uri, mime\_type='video/mp4')
  st.video(video\_highlights\_url)
  st.write("Generate highlights for the video.")
  prompt = """Answer the following questions using the video only:
  What is the profession of the girl in this video?
  Which features of the phone are highlighted here?
  Summarize the video in one paragraph.
  """
  tab1, tab2 = st.tabs(["Response", "Prompt"])
  video\_highlights\_description = st.button("Generate video highlights", key="video\_highlights\_description")
  with tab1:
  if video\_highlights\_description and prompt:
  with st.spinner("Generating video highlights"):
  response = get\_gemini\_response(client, [prompt, video\_highlights\_vid], config)
  st.markdown(response)
  logging.info(response)
  with tab2:
  st.write("Prompt used:")
  st.write(prompt,"\n","{video\_data}")
  EOF

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `f0137860fd9745b8` | Provenance: `extracted_page`

The code above builds the UI of the **Video highlights** tab. A video is used along with text to prompt the model to generate highlights from the video.

### Test the app - Video playground - Video highlights tab

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.

**Note:** In the Streamlit app UI, there is a possibility that **video highlights** tab may not be updated when the same file is modified multiple times. If the app UI is not updated even after refreshing the browser, close the Streamlit app, go to the Cloud Shell terminal where Streamlit is running, and terminate the running Streamlit process. Then relaunch the application.
2. Click **Video Playground**, and then click **Video highlights**.
3. The tab displays the video that will be used to prompt the model. Click to play the video.
4. Click **Generate video highlights**.
5. View the response from the model.

The response contains the answers to the questions that were provided in the prompt to the model. The answers list features from the video such as the girl's profession, and the features of the phone that are used. The response also contains a summary description of the scenes in the video.

To verify the objective, click **Check my progress**.
Video playground with the video highlights tab is developed.

## Task 8. Generate video location

In this task, you use the  model to determine the location where the scene in the video takes place.

### Update the Image Playground tab - Video geolocation

- To implement code for the **Video geolocation** tab in the **Video Playground** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `51c8acf6a7bb9f4b` | Provenance: `extracted_page`

cat >> ~/gemini-app/app\_tab3.py <<EOF
  with video\_geoloc:
  video\_geolocation\_uri = "gs://cloud-training/OCBL447/gemini-app/videos/bus.mp4"
  video\_geolocation\_url = "https://storage.googleapis.com/"+video\_geolocation\_uri.split("gs://")[1]
  video\_geolocation\_vid = types.Part.from\_uri(file\_uri=video\_geolocation\_uri, mime\_type='video/mp4')
  st.video(video\_geolocation\_url)
  st.markdown("""Answer the following questions from the video:
  - What is this video about?
  - How do you know which city it is?
  - What street is this?
  - What is the nearest intersection?
  """)
  prompt = """Answer the following questions using the video only:
  What is this video about?
  How do you know which city it is?
  What street is this?
  What is the nearest intersection?
  """
  tab1, tab2 = st.tabs(["Response", "Prompt"])
  video\_geolocation\_description = st.button("Generate", key="video\_geolocation\_description")
  with tab1:
  if video\_geolocation\_description and prompt:
  with st.spinner("Generating location information"):
  response = get\_gemini\_response(client, [prompt, video\_geolocation\_vid], config)
  st.markdown(response)
  logging.info(response)
  with tab2:
  st.write("Prompt used:")
  st.write(prompt,"\n","{video\_data}")
  EOF

The code above builds the UI of the **Video geolocation** tab. A video is used along with text to prompt the model to answer questions about the video that include location information about entities seen in the video.

### Test the app - Video playground - Video geolocation tab

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `852c5fd4eeca1b8b` | Provenance: `extracted_page`

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.
2. Click **Video Playground**, and then click **Video geolocation**.
3. The tab displays the video that will be used to prompt the model. Click to play the video.
4. Click **Generate**.
5. View the response from the model.

The response contains the answers to the questions that were provided in the prompt to the model. The answers include the location information as requested.

To verify the objective, click **Check my progress**.
Video playground with the video geolocation tab is developed.

## Task 9. Generate the image playground

In this task, you use the  model to process images and receive recommendations and information from the images that are supplied to the model.

### Develop tab4 - Image Playground

In this subtask, you implement the code for the **Image Playground** tab, and the code to interact with the model to generate recommendations from an image.

1. To write code that renders the **Image Playground** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `96ce2bc36cdd8803` | Provenance: `extracted_page`

cat > ~/gemini-app/app\_tab4.py <<EOF
   import streamlit as st
   from google import genai
   from google.genai import types
   from response\_utils import \*
   import logging
   # render the Image Playground tab with multiple child tabs
   def render\_image\_playground\_tab(client: genai.Client):
   recommendations, screens, diagrams, equations = st.tabs(["Furniture recommendation", "Oven instructions", "ER diagrams", "Math reasoning"])
   config = types.GenerateContentConfig(
   temperature=0.1,
   max\_output\_tokens=4096,
   )
   with recommendations:
   room\_image\_uri = "gs://cloud-training/OCBL447/gemini-app/images/living\_room.jpeg"
   chair\_1\_image\_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair1.jpeg"
   chair\_2\_image\_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair2.jpeg"
   chair\_3\_image\_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair3.jpeg"
   chair\_4\_image\_uri = "gs://cloud-training/OCBL447/gemini-app/images/chair4.jpeg"
   room\_image\_url = "https://storage.googleapis.com/"+room\_image\_uri.split("gs://")[1]
   chair\_1\_image\_url = "https://storage.googleapis.com/"+chair\_1\_image\_uri.split("gs://")[1]
   chair\_2\_image\_url = "https://storage.googleapis.com/"+chair\_2\_image\_uri.split("gs://")[1]
   chair\_3\_image\_url = "https://storage.googleapis.com/"+chair\_3\_image\_uri.split("gs://")[1]
   chair\_4\_image\_url = "https://storage.googleapis.com/"+chair\_4\_image\_uri.split("gs://")[1]
   room\_image = types.Part.from\_uri(file\_uri=room\_image\_uri, mime\_type='image/jpeg')
   chair\_1\_image = types.Part.from\_uri(file\_uri=chair\_1\_image\_uri,mime\_type='image/jpeg')
   chair\_2\_image = types.Part.from\_uri(file\_uri=chair\_2\_image\_uri,mime\_type='image/jpeg')
   chair\_3\_image =

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `49716405cbddf41c` | Provenance: `extracted_page`

types.Part.from\_uri(file\_uri=chair\_3\_image\_uri,mime\_type='image/jpeg')
   chair\_4\_image = types.Part.from\_uri(file\_uri=chair\_4\_image\_uri,mime\_type='image/jpeg')
   st.image(room\_image\_url,width=350, caption="Image of a living room")
   st.image([chair\_1\_image\_url,chair\_2\_image\_url,chair\_3\_image\_url,chair\_4\_image\_url],width=200, caption=["Chair 1","Chair 2","Chair 3","Chair 4"])
   st.write("Our expectation: Recommend a chair that would complement the given image of a living room.")
   prompt\_list = ["Consider the following chairs:",
   "chair 1:", chair\_1\_image,
   "chair 2:", chair\_2\_image,
   "chair 3:", chair\_3\_image, "and",
   "chair 4:", chair\_4\_image, "\n",
   "Determine which chair would be suitable for the following room:",
   room\_image
   ]
   tab1, tab2 = st.tabs(["Response", "Prompt"])
   generate\_image\_description = st.button("Generate recommendation", key="generate\_image\_description")
   with tab1:
   if generate\_image\_description and prompt\_list:
   with st.spinner("Generating recommendation using Gemini..."):
   response = get\_gemini\_response(client, prompt\_list, config)
   st.markdown(response)
   logging.info(response)
   with tab2:
   st.write("Prompt used:")
   st.text(prompt\_list)
   EOF
2. View the contents of the `app_tab4.py` file:

cat ~/gemini-app/app\_tab4.py

The `render_image_playground_tab` function builds the UI that enables the app user to interact with the Gemini model. It creates a set of tabs: "Furniture recommendation", "Oven instructions", "ER diagrams", "Math reasoning" in the UI. You write the code for the remaining tabs in subsequent tasks in this lab.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `75f6653ee95af423` | Provenance: `extracted_page`

In the `Furniture recommendation` tab, a living room scene is used to perform visual understanding. Along with a set of additional images of chairs, the code uses the model to get a recommendation of a chair that complements the living room scene.

The code uses more than one text prompt and the images of the living room and chairs, and provides that in a list to the model. The `types.Part` class is used to obtain the image from the multi-part content URI that is hosted in a Cloud Storage bucket. The prompt also specifies a tabular format for the model output, and to include the rationale for the recommendation.

### Modify the main app entry point

- To add UI content for **tab4 (Image Playgroud)** to the app, run the following command:

cat >> ~/gemini-app/app.py <<EOF
  # Render image playground tab
  from app\_tab4 import render\_image\_playground\_tab
  with tab4:
  render\_image\_playground\_tab(client)
  EOF

### Test the app - Image Playground tab

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.
2. Click **Image Playground**, and then click **Furniture recommendation**.

The tab displays the images of the *living room*, and *chairs*.
3. Click **Generate recommendation**.

If you receive this error: **google.api\_core.exceptions.FailedPrecondition: 400 Service agents are being provisioned (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>). Service agents are needed to read the Cloud Storage file provided. So please try again in a few minutes.**, wait for a few minutes, and then click **Generate recommendation** again.
4. View the response from the model.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `ea3d23e3220101ba` | Provenance: `extracted_page`

The response is in tabular format as requested in the prompt. The model recommends two of the four chairs, and provides the rationale for the recommendation.

To verify the objective, click **Check my progress**.
Application image playground with furniture recommendation tab is developed.

## Task 10. Analyze image layout

In this task, you use the  model to extract information from an image after analyzing it's layout of icons and text.

### Update the Image Playground tab - Oven instructions

Equipped with the ability to extract information from visual elements on screens, Gemini can analyze screenshots, icons, and layouts to provide a holistic understanding of the depicted scene. In this task, you provide an image of a kitchen oven's control panel to the model, and then prompt the model to generate instructions for a specific function.

- To implement code for the **Oven instructions** tab in the **Image Playground** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `02ff19de01593b3e` | Provenance: `extracted_page`

cat >> ~/gemini-app/app\_tab4.py <<EOF
  with screens:
  oven\_screen\_uri = "gs://cloud-training/OCBL447/gemini-app/images/oven.jpg"
  oven\_screen\_url = "https://storage.googleapis.com/"+oven\_screen\_uri.split("gs://")[1]
  oven\_screen\_img = types.Part.from\_uri(file\_uri=oven\_screen\_uri, mime\_type='image/jpeg')
  st.image(oven\_screen\_url, width=350, caption="Image of an oven control panel")
  st.write("Provide instructions for resetting the clock on this appliance in English.")
  prompt = """How can I reset the clock on this appliance? Provide the instructions in English.
  If instructions include buttons, also explain where those buttons are physically located.
  """
  tab1, tab2 = st.tabs(["Response", "Prompt"])
  generate\_instructions\_description = st.button("Generate instructions", key="generate\_instructions\_description")
  with tab1:
  if generate\_instructions\_description and prompt:
  with st.spinner("Generating instructions using Gemini..."):
  response = get\_gemini\_response(client, [oven\_screen\_img, prompt], config)
  st.markdown(response)
  logging.info(response)
  with tab2:
  st.write("Prompt used:")
  st.text(prompt+"\n"+"input\_image")
  EOF

The code above builds the UI of the **Oven instructions** tab. An image of a kitchen oven's control panel is used along with text to prompt the model to generate instructions for a specific function that is available on the panel, in this case, resetting the clock.

### Test the app - Image playground - Oven instructions tab

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.
2. Click **Image Playground**, and then click **Oven instructions**.

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `0280f2545ef56577` | Provenance: `extracted_page`

The tab displays an image of the oven control panel.
3. Click **Generate instructions**.
4. View the response from the model.

The response contains the steps that can be used to reset the clock on the oven's control panel. It also includes instructions that indicate where to locate the button on the panel, showcasing the model's ability to analyze the layout of the panel in the image.

To verify the objective, click **Check my progress**.
Image playground with the oven instructions tab is developed.

## Task 11. Analyze ER diagrams

Gemini's multimodal capabilities enable it to comprehend diagrams and take actionable steps, such as document or code generation. In this task, you use the  model to analyze an Entity-Relationship (ER) diagram and generate documentation on the entities and relationships found in the diagram.

### Update the Image Playground tab - ER diagrams

In this task, you provide an image of an ER diagram to the model, and then prompt the model to generate documentation.

- To implement code for the **ER diagrams** tab in the **Image Playground** tab in the app's UI, run the following command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `7af137988e6cf555` | Provenance: `extracted_page`

cat >> ~/gemini-app/app\_tab4.py <<EOF
  with diagrams:
  er\_diag\_uri = "gs://cloud-training/OCBL447/gemini-app/images/er.png"
  er\_diag\_url = "https://storage.googleapis.com/"+er\_diag\_uri.split("gs://")[1]
  er\_diag\_img = types.Part.from\_uri(file\_uri=er\_diag\_uri, mime\_type='image/png')
  st.image(er\_diag\_url, width=350, caption="Image of an ER diagram")
  st.write("Document the entities and relationships in this ER diagram.")
  prompt = """Document the entities and relationships in this ER diagram."""
  tab1, tab2 = st.tabs(["Response", "Prompt"])
  er\_diag\_img\_description = st.button("Generate documentation", key="er\_diag\_img\_description")
  with tab1:
  if er\_diag\_img\_description and prompt:
  with st.spinner("Generating..."):
  response = get\_gemini\_response(client,[er\_diag\_img,prompt], config)
  st.markdown(response)
  logging.info(response)
  with tab2:
  st.write("Prompt used:")
  st.text(prompt+"\n"+"input\_image")
  EOF

The code above builds the UI of the **ER diagrams** tab. An image of an ER diagram is used along with text to prompt the model to generate documentation about the entities and relationships found in the diagram.

### Test the app - Image playground - ER diagrams tab

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.
2. Click **Image Playground**, and then click **ER diagrams**.

The tab displays the ER diagram image.
3. Click **Generate documentation**.
4. View the response from the model.

The response contains the list of entities and their relationships found in the diagram.

To verify the objective, click **Check my progress**.
Image playground with ER diagrams tab is developed.

## Task 12. Math reasoning

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `eac3124e505650d5` | Provenance: `extracted_page`

can also recognize math formulas and equations and extract specific information from them. This capability is particularly useful for generating explanations for math problems.

### Update the Image Playground tab - Math reasoning

In this task, you use the  model to extract and interpret a math formula from an image.

- To implement code for the **Math reasoning** tab in the **Image Playground** tab in the app's UI, run the following command:

cat >> ~/gemini-app/app\_tab4.py <<EOF
  with equations:
  math\_image\_uri = "gs://cloud-training/OCBL447/gemini-app/images/math\_eqn.jpg"
  math\_image\_url = "https://storage.googleapis.com/"+math\_image\_uri.split("gs://")[1]
  math\_image\_img = types.Part.from\_uri(file\_uri=math\_image\_uri, mime\_type='image/jpeg')
  st.image(math\_image\_url,width=350, caption="Image of a math equation")
  st.markdown(f"""
  Ask questions about the math equation as follows:
  - Extract the formula.
  - What is the symbol right before Pi? What does it mean?
  - Is this a famous formula? Does it have a name?
  """)
  prompt = """Follow the instructions.
  INSTRUCTIONS:
  - Extract the formula.
  - What is the symbol right before Pi? What does it mean?
  - Is this a famous formula? Does it have a name?
  """
  tab1, tab2 = st.tabs(["Response", "Prompt"])
  math\_image\_description = st.button("Generate answers", key="math\_image\_description")
  with tab1:
  if math\_image\_description and prompt:
  with st.spinner("Generating answers for formula using Gemini..."):
  response = get\_gemini\_response(client, [math\_image\_img, prompt], config)
  st.markdown(response)
  logging.info(response)
  with tab2:
  st.write("Prompt used:")
  st.text(prompt)
  EOF

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `50ebb2660892dddc` | Provenance: `extracted_page`

The code above builds the UI of the **Math reasoning** tab. An image of a math equation is used along with text to prompt the model to generate answers and other characteristics about the equation.

### Test the app - Image playground - Math reasoning tab

1. To reload and view the updated app UI, refresh your browser tab or window that displays your app.
2. Click **Image Playground**, and then click **Math reasoning**.

The tab displays the image containing the math equation.
3. Click **Generate answers**.
4. View the response from the model.

The response contains the answers to the questions supplied in the prompt to the model.
5. In the original Cloud Shell window, end the app and return to the command prompt by pressing **control+c**.

To verify the objective, click **Check my progress**.
Image playground with the math reasoning tab is developed.

## Task 13. Deploy the app to Cloud Run

Now that you've tested the app locally, you can make it available to others by deploying the app to Cloud Run on Google Cloud. Cloud Run is a managed compute platform that lets you run application containers on top of Google's scalable infrastructure.

### Set up the environment

1. Make sure you are in the `app` directory:

cd ~/gemini-app
2. Verify that the GOOGLE\_CLOUD\_PROJECT and GOOGLE\_CLOUD\_LOCATION environment variables are set:

echo "GOOGLE\_CLOUD\_LOCATION=${GOOGLE\_CLOUD\_PROJECT}"
   echo "GOOGLE\_CLOUD\_LOCATION=${GOOGLE\_CLOUD\_LOCATION}"
3. If these environment variables are not set, then run the command to set them:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `3243bc2d24e51957` | Provenance: `extracted_page`

export GOOGLE\_CLOUD\_PROJECT={{{project\_0.project\_id|set at lab start}}}
   export GOOGLE\_CLOUD\_LOCATION={{{project\_0.default\_region|set at lab start}}}
   echo "GOOGLE\_CLOUD\_PROJECT=${GOOGLE\_CLOUD\_PROJECT}"
   echo "GOOGLE\_CLOUD\_LOCATION=${GOOGLE\_CLOUD\_LOCATION}"
4. Set environment variables for your service and artifact repository:

SERVICE\_NAME='gemini-app-playground' # Name of your Cloud Run service.
   AR\_REPO='gemini-app-repo' # Name of your repository in Artifact Registry that stores your application container image.
   echo "SERVICE\_NAME=${SERVICE\_NAME}"
   echo "AR\_REPO=${AR\_REPO}"

### Create the Docker repository

1. To create the repository in Artifact Registry, run the command:

gcloud artifacts repositories create "$AR\_REPO" --location="$GOOGLE\_CLOUD\_LOCATION" --repository-format=Docker
   Artifact Registry ia a Google Cloud service that provides a single location for storing and managing your software packages and Docker container images.
2. Set up authentication to the repository:

gcloud auth configure-docker "$GOOGLE\_CLOUD\_LOCATION-docker.pkg.dev"

### Build the container image

We'll use a `Dockerfile` to build the container image for our application. A `Dockerfile` is a text document that contains all the commands that a user could call on the command line to assemble a container image. It is used with [Docker](https://docs.docker.com/get-started/overview/), a container platform that builds and runs container images.

1. To create a `Dockerfile`, run the command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `4d3d49c3b8439802` | Provenance: `extracted_page`

cat > ~/gemini-app/Dockerfile <<EOF
   FROM python:3.10
   EXPOSE 8080
   WORKDIR /app
   COPY . ./
   RUN pip install -r requirements.txt
   ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8080", "--server.address=0.0.0.0"]
   EOF
2. To build the container image for your app, run the command:

gcloud builds submit --tag "${GOOGLE\_CLOUD\_LOCATION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${AR\_REPO}/${SERVICE\_NAME}"
   The `gcloud builds submit` command submits a build using Cloud Build. When used with the **tag** flag, Cloud Build uses a Dockerfile to build a container image from the application files in your source directory.

Cloud Build is a service that executes builds based on your specifications on Google Cloud, and produces artifacts such as Docker containers or Java archives.

Wait until the command finishes before advancing to the next step.

### Deploy and test your app on Cloud Run

The final task is to deploy the service to Cloud Run with the image that was built and pushed to the repository in Artifact Registry.

1. To deploy your app to Cloud Run, run the command:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `f453af21bad9d433` | Provenance: `extracted_page`

gcloud run deploy "$SERVICE\_NAME" \
   --port=8080 \
   --image="${GOOGLE\_CLOUD\_LOCATION}-docker.pkg.dev/${GOOGLE\_CLOUD\_PROJECT}/${AR\_REPO}/${SERVICE\_NAME}" \
   --allow-unauthenticated \
   --region=$GOOGLE\_CLOUD\_LOCATION \
   --platform=managed \
   --project=$GOOGLE\_CLOUD\_PROJECT \
   --set-env-vars=GOOGLE\_CLOUD\_PROJECT=$GOOGLE\_CLOUD\_PROJECT,GOOGLE\_CLOUD\_LOCATION=$GOOGLE\_CLOUD\_LOCATION,GOOGLE\_GENAI\_USE\_VERTEXAI=True
2. After the service is deployed, a URL to the service is generated in the output of the previous command. To test your app on Cloud Run, navigate to that URL in a separate browser tab or window.
3. Choose the app functionality that you want to test. The app will use the Gemini API to generate and display the responses.

To verify the objective, click **Check my progress**.
Application is deployed to Cloud Run.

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

## Congratulations!

In this lab you:

### [page] Overview
Source: https://partner.skills.google/paths/82/course_sessions/47910717/labs/633123
ID: `94ad620fc036b81f` | Provenance: `extracted_page`

- Developed a Python app using the Streamlit framework and the gen AI SDK.
- Developed code to interact with the  model using the Gemini API in Agent Platform.
- Used text prompts with the model to generate a story and marketing campaign.
- Used text, images, and videos with the model to process and extract information from images and videos.
- Deployed and tested the app on Cloud Run.

### Next Steps/Learn More

- [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
- [Models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/overview)
- [Gemini API reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference)
- [Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview)
- [Cloud Build](https://cloud.google.com/build/docs/overview)
- [Cloud Run](https://cloud.google.com/run/docs/overview/what-is-cloud-run)

**Manual Last Updated November 6, 2026**
**Lab Last Tested November 6, 2026**

Copyright 2026 Google LLC All rights reserved. Google and the Google logo are trademarks of Google LLC. All other company and product names may be trademarks of the respective companies with which they are associated.

Previous

Next

