# FastAPI Todo App

A todo-list web app built with FastAPI, SQLAlchemy, and server-rendered Jinja2 templates. The frontend and backend are served by the same FastAPI application; no separate frontend build or development server is needed.

## Live demo

[Open the deployed app](https://fastapi-todo-app-nels.onrender.com/)

## Features

- Register and sign in to a user account
- Create, view, edit, complete, and delete personal todos
- Manage account details through the API
- JWT-based authentication
- Admin-only todo management endpoints

## Tech stack

- **Backend:** Python, FastAPI, SQLAlchemy, Alembic
- **Frontend:** Jinja2 HTML templates, Bootstrap, CSS, and JavaScript
- **Database:** PostgreSQL in the deployed configuration (free version deployed on render will work till Jan 17, 2027); SQLite can be used for local development

## Get started locally

### 1. Prerequisites

Install Python 3.10 or later and Git. Run all commands from the repository root (the directory containing `requirements.txt`).

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, you can activate the environment from Command Prompt instead:

```bat
.venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Configure a local database

The current database configuration in `TodoApp/database.py` points to the hosted PostgreSQL database. For an independent local setup, switch it to SQLite before starting the app:

1. Comment out the active PostgreSQL URL and its `create_engine` line.
2. Uncomment the SQLite URL and engine lines near the top of the file.

The SQLite configuration should be:

```python
SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False})
```

The app creates its tables when it starts. The SQLite database file will be created in the repository root. Keep the existing `SessionLocal` and `Base` definitions in place.

> The deployed PostgreSQL database is managed separately. Do not use production database credentials for local development.

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Start the backend and frontend

```bash
uvicorn TodoApp.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The root page redirects to the todo page; register an account first, then sign in. The HTML templates are in `TodoApp/templates/`, and the CSS/JavaScript assets are in `TodoApp/static/`.

The interactive API reference is available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). The health endpoint is [http://127.0.0.1:8000/healthy](http://127.0.0.1:8000/healthy).

## Run tests

With the virtual environment active and dependencies installed, run:

```bash
pytest
```

## Project layout

```text
TodoApp/
  main.py          FastAPI application entry point
  database.py      SQLAlchemy engine and session configuration
  models.py        Database models
  routers/         Authentication, todos, users, and admin routes
  templates/       Jinja2 frontend pages
  static/          CSS and JavaScript assets
  test/            Automated tests
requirements.txt   Python dependencies
```
