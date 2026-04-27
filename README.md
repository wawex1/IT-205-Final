# School Management System

A Django web application for managing students, subjects, and grade records.

## Features

- Student management (CRUD)
- Subject management (CRUD)
- Grade record management (CRUD)
- Enroll students into subjects from the subject detail page
- View enrolled students and edit grades by subject
- Case-insensitive search across students and subjects
- User authentication
- Instagram-style dark UI with black and blue theme
- Bootstrap 5 UI

## Setup Instructions

1. Clone or download the project.

2. Create a virtual environment:
   ```powershell
   python -m venv .venv
   ```

3. Activate the virtual environment:
   - Windows: `.\.venv\Scripts\Activate.ps1`
   - Linux/Mac: `source .venv/bin/activate`

4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

5. Run migrations:
   ```powershell
   python manage.py migrate
   ```

6. Create a superuser:
   ```powershell
   python manage.py createsuperuser
   ```

7. Run the server:
   ```powershell
   python manage.py runserver
   ```

8. Access the application at http://127.0.0.1:8000/

9. Login with your superuser credentials.

## Notes

- The homepage redirects to login if you are not authenticated.
- Subjects can now display enrolled students and allow grade editing per student.
- Search inputs use case-insensitive matching for easier lookup.
- The app includes a custom black/blue theme loaded from `school_management/static/css/theme.css`.

## Apps

- **Students**: Core entity for student information.
- **Subjects**: Create subjects, search students, and enroll students into subjects.
- **Grades**: List subjects with enrolled students and edit grades by subject.

## Admin

Access Django Admin at http://127.0.0.1:8000/admin/ to manage data.