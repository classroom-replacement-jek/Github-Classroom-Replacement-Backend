# Github Classroom Replacement - Backend Repo
_originally created by Edward Mercado, Kammy Lam, and Johnny Wu_

## What is this repository?
This is the backend repository for Whalen's replacement of Github Classroom. Before it was taken down, it was a platform where teachers could assign projects with template repositories to students, and track their progress. However, Microsoft discontinued the service leading into the 2026 school year. This recreates Github Classroom, so we can continue using it.

## Installations
You need to install the following to work on the project (installation commands can be found on various documentation sites):

1) Python (version 3.15): This is written in Python.
2) A Python Package Manager: 
<br> _(I use pip as I am comfortable with it, but I recommend uv for future use)_

3) Django (version 6.1.3): Most backends written in Advanced CS will be written in Django due to its strong auth and ease of use.
4) Django Rest Framework (version 3.18.3): Makes creating a Web API with Django much easier, as there are a lot of functions baked into it.
5) Django Rest Framework, Simple JWT (version 5.5.1): allows for JSON Web Tokens, which are used to authenticate logins, sessions, refreshes, etc.

* Remember, when you work with Python, _always use a Virtual Environment!_

## How to Run the Project
If you already know Django, this should be trivial. However, in case you need reference:

1) Activate your Virtual Environment (creating a Virtual Environment named venv):

```macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

```Windows
python -m venv venv
venv\Scripts\activate.bat
```

2) After your Virtual Environment has been created, you can run the following:

```macOS/Linux
cd backend
python3 manage.py runserver
```

```Windows
cd backend
python manage.py runserver
```

3) There are other commands you can use after `python manage.py`:
- `makemigrations`: scans for changes in your `models.py` files and creates migration files
- `showmigrations`: lists your migrations
- `sqlmigrate`: displays the raw SQL statements an SQL file will execute
- `migrate`: applies/unapplies the generated migration files created with `makemigrations`
- `test`: runs the tests in your `tests.py` files
- _etc. there are probably more but these are the only ones you really need_

## Basic Directory Structure
```text
backend/
├── assignments/
    ├── migrations/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── permissions.py
    ├── serializers.py
    ├── tests.py
    ├── urls.py
    ├── views.py
├── assignments_students/
├── backend/
    ├── __init__.py
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    ├── wsgi.py
├── classes/
├── users/
```

All apps (`assignments`, `assignments_students`, `classes`, and `users`) have the same file names underneath with similar funcitons. Quick review:
1) `__init__.py`: blank file, helps with running the code
2) `admin.py`: where you register apps to be viewed in the admin panel
3) `apps.py`: basic config for the app, automatically generated for you
4) `models.py`: where you define fields and their data types for each table in the databse
5) `permissions.py`: where you define permission statements (basically, who can access what), a bunch of if statements that takes the user's relationship with a target object, `user_type`, authentication status, HTTP request method etc. and determines if the view is suitable
6) `serializers.py`: used for the API to convert between Python objects and other language objects (ex. JSON)
7) `tests.py`: creates sample HTTP requests and tests them, ensures that the correct users have access to what (basically checking your work, ensuring your URLs, permissions, and models are set up correctly)
8) `urls.py`: configures the URLs that are used by the frontend, remember this is an API and you need routes
9) `views.py`: configures the views with Viewsets, bundles all of the HTTP method code together

Under `backend/backend/`, you do not need to touch most of these files. You really only need to edit `urls.py`, as this is where you globally connect all of your URLs in the backend repository.

## Apps' Details

1) `assignments`: Configures the basic assignment data. This includes its name, due date, description, etc. The only foreign key relationships here are to its creator (a teacher, such as Mr. Whalen), and the class it was assigned under (such as APCSP Period 6). Note that these are **not personalized to each student**, and only hold the general information that all students see.
2) `assignments_students`: Configures the relationships between assignments and student users. One row of this table will be created for **each** student every time a new assignment is created in their class. This tracks the assignment it refers to, the student that was assigned it, and its status (Not Completed, In Progress, or Submitted).
3) `classes`: Stores class data, such as its teacher, name, and class code. Note that it does *not* store the students in the class, as these relationships are stored in the user model.
4) `users`: Stores user data, such as their email, username, etc. Key fields to note:
    - `grad_year`: the year that they graduate (stored as an integer, so we can flush them out of the Github Organization when their time is up). For teachers, this is set to _none_, as we can remove them normally.
    - `user_type`: Determines whether they are a student, teacher, or admin (developers), and is passed through permissions.
    - `classes_in`: A Many to Many Field, stores the IDs of the classes the user is enrolled in. For teachers, this should be _none_. 

## Details about Permissions:

I feel most of the files under most apps should be self explanatory, but here are explanations for the permissions.

* For all apps, has_permission will allow `POST` and `GET ALL` requests, but is the preliminary permission for has_object_permission, which determines the other, single-object permissions.

1) `assignments`:
    - Assignments should only be able to be posted by authenticated teachers/superusers. Since it is restricted to teachers/superusers, I'm not too worried about people being mischievous and posting assignments that are not under their class.
    - For non-destructive methods, I allow the permission.
    - For other methods (such as `PUT`, `PATCH`, and `DELETE`) , I allow it for the creator (for example, what if the teacher needs to edit or delete an existing assignment?).
    - Students should not have access to destructive methods.
    - If none of these checks end the function, I lastly check to see if the user is either an admin, or if they are the teacher of the class the assignment refers to.
    - Finally, one last guard check that returns `False`, because I'd rather a check fail in a weird edge-case that we'd fix later than give some random Freshman access to editing assignments on accident.

2) `assignments_students`:
    - `GET ALL` and `POST` should only be accessible to teachers. `POST` will be run automatically for each student when an assignment is created, and `GET ALL` should not be given to students as it allows them to track the assignment status of others.
    - The safe methods and `PATCH` are accessible by the correct student. The safe methods are so that students can see the status of their own assignment, and `PATCH` is so they can edit the status of their assignment (ex. Not Submitted => In Progress).
    - `DELETE` is accessible to teachers, if they wish to unassign an assignment to a student.
    - I don't see any scenario where you'd need to use `PUT`, so I never allow it. That, plus a final guard clause with returning `False` for the same reason as before.

3) `classes`:
    - `POST` should only be accessible to teachers.
    - `GET ALL` is only accesssible to admins. Teachers should only be able to see the classes they own. Students should only see the classes they are in.
    - `PATCH`, `PUT` and `DELETE` should only be accessible to either teachers that own that specific class.

4) `users`:
    - New users can be created by any.
    - `GET ALL` is only accessible to teachers.
    - `PATCH`, `PUT` and `DELETE` should only be accessible to the user editing their own information or a teacher.
