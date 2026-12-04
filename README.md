# QueueSine

Simple restaurant reservation app written in Django + Bootstrap + HTMX.

This project is intended to be used as a part of my senior project, replacing [restaurant-pos](https://github.com/Jangsoodlor/restaurant-pos) due to changes to the senior project's scope and requirements.

This project uses [GraphQuest's Restaurant Menu Items](https://www.kaggle.com/datasets/graphquest/restaurant-menu-items) dataset

## Installation

### Prerequisites

- [Python](https://www.python.org/)
- [pnpm](https://pnpm.io/) (for managing Bootstrap and HTMX dependencies)
- [PostgreSQL](https://www.postgresql.org/)

### Installation Steps

1. Clone or download this repository

1. *Optional:* Create a virtual environment for this project and activate it ([how?](https://docs.python.org/3/library/venv.html))

1. Install required packages
    ```bash
    pip install -r requirements.txt
    pnpm install
    ```

1. Copy `.env.example` to `.env` and enter your PostgreSQL configuration

1. Make database migrations and migrate your database.
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

1. *Optional:* Seed initial data
    ```bash
    python manage.py seed --limit=50
    ```

1. Configure [WhiteNoise](https://whitenoise.readthedocs.io/en/stable/index.html#) static files
    ```bash
    python manage.py collectstatic
    ```

1. Run Django
    Development server:
    ```bash
    python manage.py runserver
    ```
    Production (with [gunicorn](https://gunicorn.org/quickstart/)):
    ```bash
    gunicorn mysite.wsgi
    ```

1. Visit `http://localhost:8000` and enjoy!
