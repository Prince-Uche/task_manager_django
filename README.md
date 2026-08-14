# Django Task Manager

Simple task manager using Django and PostgreSQL.

## Setup

1. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate

2. Install dependencies:
   pip install -r requirements.txt

3. Create PostgreSQL database and user:
   CREATE DATABASE task_manager;
   CREATE USER task_user WITH PASSWORD 'task_password';
   GRANT ALL PRIVILEGES ON DATABASE task_manager TO task_user;

4. Run migrations:
   python manage.py migrate

5. Create admin user:
   python manage.py createsuperuser

6. Start server:
   python manage.py runserver

Open http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/

## PostgreSQL configuration

Edit config/settings.py if your PostgreSQL credentials differ.
