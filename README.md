# School Records Management

A Django web app for managing student records. It supports Create, Read, Update and Delete (CRUD) for students, with a styled interface.

Built with Python, Django, HTML and CSS as a practice project.

Author: JULES IKE

## Features

- List all students
- Add a student
- Edit a student
- Delete a student, with a confirmation page
- Django admin site

## How to run it

1. Download the project and open the folder.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it on Windows PowerShell: `.venv\Scripts\Activate.ps1`
4. Install the requirements: `pip install -r requirements.txt`
5. Create the database: `python manage.py migrate`
6. Create an admin user: `python manage.py createsuperuser`
7. Start the server: `python manage.py runserver`
8. Open http://127.0.0.1:8000/students/ in your browser

## Notes

This project uses made-up student data for practice.