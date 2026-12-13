# Django Link Shortener

A URL shortener web application built with **Django 5.2**, **PostgreSQL**, and **Docker**.

## Prerequisites

- **Docker** & **Docker Compose** (recommended)
- **Python 3.12+** *(only required if running locally without Docker)*

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Hossein-YB/django-link-shortener.git
cd django-link-shortener
```

### 2. Configure environment variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Open `.env` and set your configuration values:

```env
# Django settings
SECRET_KEY=your-generated-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database settings
DB_ENGINE=postgresql
DB_PORT=5432
DB_NAME=HELLO_DJANGO
DB_USER=U_HELLO
DB_PASSWORD=change_this_password
DB_HOST=db
```

### 3. Generate a `SECRET_KEY`

Generate a secure secret key and paste it into `SECRET_KEY` inside your `.env` file:

**Using Docker (no local Python/Django setup needed):**
```bash
docker compose run --rm --no-deps django-web python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```


### 4. Build and start the containers

```bash
docker compose up --build -d
```

### 5. Run migrations and create a superuser

```bash
docker compose exec django-web python manage.py migrate
docker compose exec django-web python manage.py createsuperuser
```

### 6. Open in your browser

- **App:** http://localhost:8000/
- **Admin Panel:** http://localhost:8000/admin/
