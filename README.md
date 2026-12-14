# Task Management REST API

A RESTful API built using Python, Django, Django REST Framework, and PostgreSQL to manage tasks efficiently.

## Features

- Create, retrieve, update, and delete tasks (CRUD).
- Filter tasks by status and priority.
- Search tasks by title.
- Pagination for task listing.
- Input validation and error handling.
- Interactive API documentation using Swagger UI.

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- drf-spectacular (Swagger UI and OpenAPI documentation)

## Project Structure

```text
task-management-rest-api/
├── task_api/
├── tasks/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Task-Management.git
cd Task-Management
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Database Configuration

Create a PostgreSQL database and configure your database credentials using environment variables in a `.env` file.

Do not commit your `.env` file to GitHub.

## Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Start Development Server

```bash
python manage.py runserver
```

## API Documentation

Swagger UI:

`http://127.0.0.1:8000/api/docs/`

OpenAPI Schema:

`http://127.0.0.1:8000/api/schema/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/tasks/ | List all tasks |
| POST | /api/tasks/ | Create a task |
| GET | /api/tasks/{id}/ | Retrieve a task |
| PUT | /api/tasks/{id}/ | Update a task |
| PATCH | /api/tasks/{id}/ | Partially update a task |
| DELETE | /api/tasks/{id}/ | Delete a task |

## Purpose

This project was developed as a hands-on backend learning project to understand Django, REST API development, database integration, and backend application architecture.