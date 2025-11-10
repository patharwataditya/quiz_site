# SQLite Quizzer (Django)

Modern multi-role quiz platform rebuilt on Django so the existing SQLite data, UI polish, and functionality from the original Flask version continue to work unchanged.

## Features

- Admin portal: manage subjects, add MCQ questions, review the full question bank.
- Student portal: self-service registration/login, subject catalog, quiz taking, scoreboard with rankings.
- Shared SQLite database at `data/quiz.db`, fully compatible with the legacy schema (tables `admins`, `students`, `subjects`, `questions`, `scores`).
- Default admin bootstrap (`admin` / `admin123`) created automatically if the `admins` table is empty.

## Quick Start

```bash
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run migrations (creates tables if they do not exist)
python manage.py migrate

# 4) Start the site
python manage.py runserver
# Visit http://127.0.0.1:8000
```

Existing `data/quiz.db` files from the former Flask app can be reused directly—no data export/import is required.

## Project Layout

```
quiz_app/
  manage.py
  quiz_site/          # Django project settings/urls
  quiz/               # Application with models, views, forms, urls
  templates/          # Shared HTML templates (ported from Flask -> Django)
  static/             # Global assets (CSS etc.)
  data/quiz.db        # SQLite datastore (auto-created if missing)
```

## Environment Variables

| Variable | Description | Default |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Secret key for Django | `change-me-in-production` |
| `DJANGO_DEBUG` | Toggle debug mode (`true`/`false`) | `true` |
| `DJANGO_ALLOWED_HOSTS` | Space-separated list of allowed hosts | empty (localhost only) |

## Default Accounts

```
Admin username: admin
Admin password: admin123
```

Create student accounts through the registration page. Passwords are hashed via Django’s password utilities (compatible with the legacy Werk­zeug hashes when migrating data).
