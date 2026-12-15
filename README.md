# Task Management REST API

A JSON API built using Django and PostgreSQL to manage tasks efficiently.

## Features

- Create, retrieve, update, and delete tasks (CRUD).
- Filter tasks by status and priority.
- Search tasks by title.
- Pagination for task listing.
- Input validation and error handling.
- Swagger UI API documentation.

## Tech Stack

- Python
- Django
- Uvicorn
- PostgreSQL

## Project Structure

```text
task-management-rest-api/
├── task_api/
├── tasks/
├── main.py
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

Set the `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` environment
variables before starting the app. PostgreSQL must be running and the database
must already exist. Do not commit credentials to GitHub.

## Run Migrations

```bash
python -m django migrate --settings=task_api.settings
```

## Start Development Server

```bash
uvicorn main:app --reload
```

The app is served at `http://127.0.0.1:8000/`.

Swagger UI: `http://127.0.0.1:8000/api/docs/`

OpenAPI schema: `http://127.0.0.1:8000/api/schema/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/tasks/ | List tasks; supports `status`, `priority`, `search`, `page`, and `page_size` query parameters |
| POST | /api/tasks/ | Create a task |
| GET | /api/tasks/{id}/ | Retrieve a task |
| PUT | /api/tasks/{id}/ | Update a task |
| PATCH | /api/tasks/{id}/ | Partially update a task |
| DELETE | /api/tasks/{id}/ | Delete a task |

Task fields: `title` (required, up to 200 characters), `description`, `status`
(`pending`, `in_progress`, or `completed`), and `priority` (`low`, `medium`, or
`high`). Requests that create or update tasks must use
`Content-Type: application/json`.

## Purpose

This project was developed as a hands-on backend learning project to understand Django, REST API development, database integration, and backend application architecture.