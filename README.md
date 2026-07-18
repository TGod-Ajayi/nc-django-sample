# nc-django-sample

A minimal Django starter project with a single `core` app that demonstrates
models, admin, templates, views, URLs, and tests.

## What's inside

- `nc_django_sample/` — project settings, root URLs, WSGI/ASGI entrypoints
- `core/` — sample app with a `Task` model, a homepage view, a JSON health
  endpoint, admin registration, and tests
- `core/templates/core/home.html` — server-rendered homepage

## Getting started

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply migrations
python manage.py makemigrations
python manage.py migrate

# 4. (Optional) create an admin user
python manage.py createsuperuser

# 5. Run the development server
python manage.py runserver
```

Then open:

- http://127.0.0.1:8000/ — homepage (list of tasks)
- http://127.0.0.1:8000/health/ — JSON health check
- http://127.0.0.1:8000/admin/ — Django admin

## Running tests

```bash
python manage.py test
```
