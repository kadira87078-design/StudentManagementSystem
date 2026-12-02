# Student Management System

A beginner-friendly Django web application for managing courses and student records from a single, responsive dashboard. The project follows a simple server-rendered architecture using Django templates, the Django ORM, SQLite, and plain CSS and JavaScript.

## Overview

Student Management System provides a focused workspace where you can:

- See student and course totals at a glance.
- Review the five most recently added students.
- Create, view, edit, and delete courses.
- Register, edit, reassign, and delete students.
- Rely on server-side validation and CSRF protection for all form submissions.
- Manage both data models through the Django admin.

Course deletion is intentionally protected: a course that still has enrolled students cannot be deleted until those students are reassigned or removed.

## Features

### Dashboard

- Displays the total number of registered students.
- Displays the total number of available courses.
- Shows the five most recently added students with their assigned courses.
- Provides quick links for adding students and courses.

### Course Management

- Add a course with a unique name and an optional description.
- Browse all courses in the course catalog.
- Edit an existing course.
- Delete a course after confirming the action on a dedicated page.
- Prevent deletion while students are enrolled in the course.
- Preserve the course and its students when a protected deletion is attempted.

### Student Management

- Add a student with a name, unique email address, age, and course assignment.
- Browse all students with their email, age, course, and available actions.
- Edit student details or move the student to another course.
- Delete a student after confirming the action on a dedicated page.
- Validate unique email addresses.
- Validate that ages are between 1 and 120.

### Form Validation and Safety

- Server-side validation is provided by Django model forms.
- Validation errors are displayed next to the relevant fields.
- All create, edit, and delete submissions use CSRF-protected forms.
- Delete confirmation pages are only shown through GET requests; records are deleted only after a POST request.
- Success and error feedback is shown through Django's messages framework.

### Django Admin

Both models are registered in the Django admin:

- Courses: name.
- Students: name, email, age, and course.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.15.2 | Runtime environment used for development |
| Django 6.1.3 | Web framework, ORM, routing, templates, and validation |
| SQLite | Local development database |
| HTML5 | Semantic page structure and accessible forms |
| CSS3 | Responsive layout and visual styling |
| JavaScript | Shared interface behavior in `static/js/main.js` |

No front-end framework or third-party Django package is required.

## Project Structure

```text
StudentManagementLearning/
├── config/
│   ├── settings.py          # Project settings
│   ├── urls.py              # Root URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── courses/
│   ├── forms.py             # CourseForm
│   ├── migrations/
│   ├── models.py            # Course model
│   ├── admin.py
│   ├── urls.py              # Course routes
│   └── views.py             # Course list/add/edit/delete views
├── students/
│   ├── forms.py             # StudentForm
│   ├── migrations/
│   ├── models.py            # Student model
│   ├── admin.py
│   ├── urls.py              # Student routes
│   └── views.py             # Student list/add/edit/delete views
├── home/
│   ├── views.py             # Dashboard view
│   └── urls.py
├── templates/
│   ├── base.html            # Shared layout, navigation, and messages
│   ├── dashboard.html
│   ├── courses/
│   │   ├── course_list.html
│   │   ├── course_form.html
│   │   ├── course_edit.html
│   │   └── course_confirm_delete.html
│   └── students/
│       ├── student_list.html
│       ├── student_form.html
│       ├── student_edit.html
│       └── student_confirm_delete.html
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── dashboard.css
│   │   ├── courses.css
│   │   └── students.css
│   └── js/
│       └── main.js
├── manage.py
├── requirements.txt
└── README.md
```

`venv/` and `db.sqlite3` are local-only files and are excluded from Git.

## Requirements

- Windows 10 or later.
- Python 3.15.2 (the version used to build and test this project).
- The packages pinned in `requirements.txt`.

Check your Python installation:

```bat
py --version
```

## Installation on Windows

### 1. Open the project directory

Open Command Prompt or PowerShell and change to the project root:

```bat
cd F:\StudentManagementLearning
```

### 2. Create a virtual environment

```bat
py -m venv venv
```

### 3. Activate the virtual environment

For Command Prompt:

```bat
venv\Scripts\activate
```

For PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks the activation script, allow it for the current terminal session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

After activation, the terminal prompt should begin with `(venv)`.

### 4. Install the dependencies

```bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Database Setup

The project uses SQLite. The migration files are already included, so apply them with:

```bat
python manage.py migrate
```

This creates the local `db.sqlite3` database. It is intentionally excluded from Git and must be created locally.

If you change the models later, create and apply new migrations:

```bat
python manage.py makemigrations
python manage.py migrate
```

## Create an Admin User

Create a superuser to access the Django admin:

```bat
python manage.py createsuperuser
```

Follow the prompts for username, email address, and password.

## Run the Development Server

```bat
python manage.py runserver
```

Open the application at:

```text
http://127.0.0.1:8000/
```

Open the Django admin at:

```text
http://127.0.0.1:8000/admin/
```

Stop the server with `Ctrl+C`.

If port 8000 is already in use, run the server on another port:

```bat
python manage.py runserver 8001
```

## Typical Workflow

1. Open the **Courses** page and add at least one course.
2. Open the **Students** page and add a student assigned to that course.
3. Use **Edit** to update a course or student.
4. Use **Delete** to open the confirmation page, then confirm or cancel.
5. Return to the **Dashboard** to see updated totals and recent students.

A course with enrolled students cannot be deleted. Reassign or delete those students first.

## Project Verification

Run Django's system checks:

```bat
python manage.py check
```

Confirm that all model changes have matching migrations:

```bat
python manage.py makemigrations --check --dry-run
```

Both commands should complete without errors. The second command should report `No changes detected`.

## Security Notes

This repository is configured for local development:

- `DEBUG = True` is enabled.
- `SECRET_KEY` is read from the `DJANGO_SECRET_KEY` environment variable.
- If `DJANGO_SECRET_KEY` is not set, `config/settings.py` uses a development-only fallback so local development continues to work.
- `ALLOWED_HOSTS` is empty for local development.

For local development, no environment variable is required. To override the fallback in PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = "replace-with-a-local-secret"
```

Before deploying publicly:

1. Set `DJANGO_SECRET_KEY` to a newly generated secret key from an environment variable or secret manager.
2. Set `DEBUG = False`.
3. Configure `ALLOWED_HOSTS` with the real domain.
4. Never commit `.env`, database files, credentials, or production secrets.
5. Review Django's deployment checklist: <https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/>

The `.gitignore` file excludes the virtual environment, SQLite database, environment files, editor settings, Python bytecode, and generated static/media directories.

## URLs

| Page | URL |
|---|---|
| Dashboard | `/` |
| Course list | `/courses/` |
| Add course | `/courses/add/` |
| Student list | `/students/` |
| Add student | `/students/add/` |
| Django admin | `/admin/` |

Edit and delete pages use primary-key routes such as `/courses/<id>/edit/` and `/students/<id>/delete/`.

## Notes

- This project is intended for learning and local development.
- It does not include authentication for the public pages, pagination, search, or bulk actions.
- The Django admin is available for superusers.
