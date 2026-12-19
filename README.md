# Student Management System

A Django and MySQL web app for staff to register students, manage their records and photographs,
search and filter the list, and see live dashboard statistics.

## Features
- Home, About and Contact pages
- Register, login, logout, change password, forgot/reset password
- Dashboard with total students, active students and course-wise counts
- Student add, view, edit and delete, with photo upload
- Search, filters (course, gender, status), sorting and pagination
- Django Admin for managing students
- Student pages need login

## Technologies
Python, Django, MySQL, PyMySQL, Pillow, HTML, CSS, Bootstrap

## Setup
1. Create the database in MySQL:
   `CREATE DATABASE student_management;`
2. Create and activate a virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install packages:
   `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in your MySQL password and a secret key.
5. Run:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
6. Open http://127.0.0.1:8000/

## Project structure
- `student_project/` settings and main URLs
- `students/` Student model, forms, views, admin
- `accounts/` register, login and password forms
- `templates/` HTML pages
- `static/` CSS
- `media/` uploaded photographs (not uploaded to GitHub)# student-management-system
# student-management-system
