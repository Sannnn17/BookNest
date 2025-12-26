bookNest (Django)

This is a minimal bookNest example built with Django.

Setup (Windows PowerShell):

1. Create virtual environment: `python -m venv .venv`
2. Activate: `.\ .venv\\Scripts\\Activate.ps1`
3. Install: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Create a superuser: `python manage.py createsuperuser`
6. Start server: `python manage.py runserver`

Open http://127.0.0.1:8000/ in your browser. Admin at `/admin/`.
