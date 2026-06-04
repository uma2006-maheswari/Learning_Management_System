# Learning Management System (LMS)

A Django-based RESTful API for a Learning Management System. This project provides core functionalities for user management (Admin, Instructor, Student) and course management.

## Features

- **User Authentication**: JWT-based authentication for secure access.
- **User Roles**: Supports three roles: ADMIN, INSTRUCTOR, and STUDENT.
- **User Management**:
  - Registration and Login.
  - Profile viewing, updating, and deletion.
- **Course Management**:
  - Create courses (Restricted to ADMIN and INSTRUCTOR).
  - Courses include details like title, description, instructor, duration, and price.

## Tech Stack

- **Framework**: Django 6.0.5
- **API**: Django REST Framework (DRF)
- **Database**: MySQL
- **Authentication**: PyJWT

## Prerequisites

- Python 3.x
- MySQL Server
- pip (Python package installer)

## Installation & Setup

1. **Clone the repository**:
   `ash
   git clone https://github.com/uma2006-maheswari/Learning_Management_System.git
   cd Learning_Management_System
   `

2. **Create a virtual environment**:
   `ash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scriptsctivate
   `

3. **Install dependencies**:
   `ash
   pip install django djangorestframework mysqlclient PyJWT
   `

4. **Database Configuration**:
   - Create a MySQL database named LMS_DB.
   - Update the DATABASES setting in Learning_Management_System/settings.py with your MySQL credentials (user, password, host, port).

5. **Run Migrations**:
   `ash
   python manage.py migrate
   `

6. **Start the Development Server**:
   `ash
   python manage.py runserver
   `

## API Endpoints

### User App (/user/)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST   | /user/ | User Login | No |
| POST   | /user/register/ | User Registration | No |
| GET    | /user/profile/ | View Profile | Yes |
| PUT    | /user/update/ | Update Profile | Yes |
| DELETE | /user/delete/ | Delete Profile | Yes |

### Course App (/course/)

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST   | /course/register/ | Create a new course | Yes (Admin/Instructor) |

## Project Structure

`
Learning_Management_System/
├── Learning_Management_System/  # Project configuration
├── course/                      # Course management app
├── user_app/                    # User management and authentication app
├── manage.py                    # Django management script
└── .gitignore                   # Git ignore file
`
