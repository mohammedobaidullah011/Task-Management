# Task Management REST API

A JSON API built with Django, PostgreSQL, and Uvicorn for managing tasks.
The ASGI entry point is [main.py](main.py), and the API routes are implemented
in [tasks/views.py](tasks/views.py).

## Features

- Create, retrieve, update, and delete tasks.
- Filter tasks by status or priority.
- Search tasks by title with a case-insensitive search.
- Paginate task results.
- Swagger UI and an OpenAPI 3.0 schema.
- PostgreSQL database integration.

## Tech Stack

- Python 3.14
- Django 6.1.4
- psycopg 3.3.10 with the binary package
- Uvicorn 0.56.0
- PostgreSQL 13 or newer

## Project Structure

```text
task-management-rest-api/
├── task_api/
│   ├── settings.py
│   └── urls.py
├── tasks/
│   ├── migrations/
│   ├── models.py
│   ├── tests.py
│   └── views.py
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

The application reads database and Django settings from environment variables.
Create the PostgreSQL database first, then set the variables before running the
migrations or server:

| Variable | Default | Description |
|---|---|---|
| `DB_NAME` | `task_manager` | PostgreSQL database name |
| `DB_USER` | `postgres` | PostgreSQL user |
| `DB_PASSWORD` | Development default | PostgreSQL password |
| `DB_HOST` | `localhost` | Database host |
| `DB_PORT` | `5432` | Database port |
| `DJANGO_SECRET_KEY` | Development-only value | Secret key |
| `DJANGO_DEBUG` | `true` | Set to `false` in production |
| `DJANGO_ALLOWED_HOSTS` | `127.0.0.1,localhost` | Comma-separated hostnames |

Do not commit real credentials or a `.env` file. The project does not currently
load `.env` files automatically, so export these variables in the shell or
configure them through your process manager.

## Run Migrations

```bash
python -m django migrate --settings=task_api.settings
```

## Run Tests

```bash
python -m django test tasks --settings=task_api.settings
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
| GET | / | API status and tasks URL |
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

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d "{\"title\":\"Practice API\",\"description\":\"Run the task tests\",\"priority\":\"high\"}"
```

List response:

```json
{
  "count": 1,
  "results": []
}
```

## Purpose

This project was developed as a hands-on backend learning project to understand Django, REST API development, database integration, and backend application architecture.