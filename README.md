# API-Focused Cookiecutter Django

A streamlined fork of [cookiecutter-django](https://github.com/cookiecutter/cookiecutter-django) optimized for Django API backends.

## What's Different

This fork removes frontend/HTML bloat and hardcodes common API backend choices, reducing the interactive prompts from ~20 to ~8.

### Hardcoded Choices

| Setting | Value |
|---------|-------|
| Docker | Always |
| Django REST Framework | Always |
| Async (ASGI) | Always |
| Auth | SimpleJWT (replaces allauth) |
| API Docs | drf-spectacular (Swagger + ReDoc) |
| Filtering | django-filter |
| Cloud Provider | AWS (S3) |
| Email | SendGrid via Anymail |
| Mailpit | Always (local dev) |
| Sentry | Always |
| Username Type | Email |

### Removed

- Bootstrap CSS, Crispy Forms, HTML templates
- django-allauth (replaced by djangorestframework-simplejwt)
- Gulp, Webpack, Node.js frontend pipeline
- Heroku deployment configs
- WhiteNoise
- Sphinx documentation boilerplate
- PyCharm IDE configs

### Added

- Health check endpoint at `/`
- JWT auth endpoints (`/api/token/`, `/api/token/refresh/`)
- django-filter for DRF queryset filtering
- Staging Docker configuration (`docker-compose.staging.yml`)
- Staging Traefik config with Let's Encrypt staging CA

## Interactive Prompts

When generating a project, you'll be asked:

1. **project_name** — Your project name
2. **description** — Project description
3. **author_name** — Your name
4. **domain_name** — Production domain
5. **open_source_license** — MIT, BSD, GPLv3, Apache, or proprietary
6. **postgresql_version** — 14-18 (default: 16)
7. **use_celery** — Yes/No
8. **ci_tool** — None, GitHub Actions, or GitLab CI

## Usage

```bash
cookiecutter gh:YOUR_USERNAME/my-django-cookiecutter
```

Or from a local clone:

```bash
cookiecutter /path/to/my-django-cookiecutter
```

## Generated Project Structure

```
my_project/
├── config/
│   ├── settings/          # base, local, production, test
│   ├── urls.py            # Health check + JWT + API router
│   ├── api_router.py      # DRF router
│   └── ...
├── my_project/
│   ├── users/             # Custom User model + API views
│   ├── templates/         # Email templates only
│   └── static/            # Admin + Swagger static files
├── compose/
│   ├── local/             # Local dev Docker
│   ├── production/        # Production Docker + Traefik
│   └── staging/           # Staging Docker + Traefik
├── docker-compose.local.yml
├── docker-compose.staging.yml
├── docker-compose.production.yml
└── ...
```

## Based On

[cookiecutter-django](https://github.com/cookiecutter/cookiecutter-django) — the gold standard Django project scaffolder.
