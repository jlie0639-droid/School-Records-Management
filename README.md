# School Records Management System

A Django-based web application for managing student records, developed as a practical project to demonstrate backend web development skills.

## Author

**Jules Ike**  


## Features

- **User Authentication:** Login required to access student records.
- **Student Management:** Add, view, edit and delete student records (full CRUD functionality).
- **Automatic Admission Numbers:** Generates unique admission numbers (STU001, STU002, etc.).
- **Search Functionality:** Search students by first name, last name or admission number.
- **Class Filtering:** Filter student records by class.
- **Pagination:** Displays 10 students per page.
- **Form Validation:** Validates student information, including names and age.
- **User Interface:** Sidebar navigation with a styled dashboard.
- **Django Admin:** Built-in administration interface for managing records.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite

## How to Run the Project

1. Download or clone the repository.
2. Open the project folder in VS Code or your preferred editor.
3. Create a virtual environment:

   `python -m venv .venv`

4. Activate the virtual environment on Windows PowerShell:

   `.venv\Scripts\Activate.ps1`

5. Install the project requirements:

   `pip install -r requirements.txt`

6. Apply database migrations:

   `python manage.py migrate`

7. Create an administrator account:

   `python manage.py createsuperuser`

8. Start the development server:

   `python manage.py runserver`

9. Open `http://127.0.0.1:8000/` in your browser and log in.

## GitHub Branches

This project contains two development branches:

- **main:** Basic version featuring student CRUD operations and simple styling.
- **advanced:** Improved version featuring authentication, automatic admission numbers, form validation, search, class filtering, pagination and an updated interface.

## Notes

- This project uses fictional student information for practice and demonstration purposes.
- The database file is not included in the repository. The application starts with an empty database after migrations are applied.
- This project is intended for learning and development purposes and is not yet configured for production deployment.

## Author's GitHub

[github.com/jlie0639-droid](https://github.com/jlie0639-droid)