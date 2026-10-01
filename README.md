
# Multi-Tenant Project Management System

A Django-based project management system designed to support multiple organizations, teams, projects, and tasks with role-based access control.

## Tech Stack

- Python 3.12
- Django 5.2.8
- SQLite (current development database)
- HTML templates for backend testing
- Tailwind CSS frontend prepared separately

## Implemented Features

- Multi-tenant organization support
- Tenant middleware
- User registration and login
- Team management and team membership
- Roles: Owner, Admin, Member, Viewer
- Role-based permissions
- Project creation, listing, editing, and deletion
- Task creation, listing, editing, and deletion
- Task assignment and priorities
- Task status management
- Due dates
- Task search, filtering, and pagination
- Dashboard with project, team, and task statistics
- Django ModelForms and basic validation
- Query optimization using `select_related`

## Project Structure

- `config/` — Django project configuration
- `apps/accounts/` — Authentication and dashboard
- `apps/organizations/` — Organization and tenant management
- `apps/teams/` — Teams and membership
- `apps/projects/` — Project management
- `apps/tasks/` — Task management
- `frontend/` — Frontend templates and Tailwind-related files

## Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Apply database migrations:

   `python manage.py migrate`

5. Create an admin account:

   `python manage.py createsuperuser`

6. Start the development server:

   `python manage.py runserver`

7. Open `http://127.0.0.1:8000/`.

## Development Status

This repository contains the current development version.
Features such as subtasks, comments, notifications, REST APIs,
automated tests, Docker configuration, and deployment are pending
or have not yet been verified as implemented.

## Security

Do not commit passwords, secret keys, `.env` files, or other
sensitive information.