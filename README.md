# CampusFix - University IT Helpdesk

CS3633 Web Programming Finalterm Lab Assessment

CampusFix helps university students and staff report IT problems,
view tickets, and edit only tickets they reported.

## Features
- Django models, admin and ORM queries
- Bootstrap 5 responsive templates
- ListView, DetailView, CreateView and UpdateView
- Login and logout, title validation and automatic reporter assignment
- Reporter-only editing with HTTP 403 for unauthorized users

## Local setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/admin/ to create sample categories, users
and tickets. Open http://127.0.0.1:8000/ for CampusFix.
The SQLite database is excluded from Git. Bootstrap CDN styling requires
internet access. The default settings are for local development only.

## Tests and documentation
Run `python manage.py test`. See `queries.txt` for ORM queries and
`chatgpt_prompt.txt` for the AI assistance prompt log.

## PostgreSQL Setup
Database: campusfix_db. Set the DB_PASSWORD environment variable before running migrations and the server. Set CAMPUSFIX_DB=sqlite to use the SQLite fallback.
