# API-Focused Cookiecutter Django — Design

## Approach

Fork & Trim: Clone upstream cookiecutter-django, remove bloat, hardcode preferences, add API-focused extras.

## Simplified cookiecutter.json

### Keep as prompts
- `project_name`, `project_slug`, `description`, `author_name`, `domain_name`, `email`, `version`
- `timezone` (default UTC)
- `postgresql_version` (default 16)
- `open_source_license`
- `use_celery` (y/n)
- `ci_tool` (None, Github, Gitlab)

### Hardcoded values
- `use_docker`: yes
- `use_drf`: yes
- `use_async`: yes
- `use_mailpit`: yes
- `use_sentry`: yes
- `cloud_provider`: AWS
- `mail_service`: Sendgrid
- `username_type`: email
- `use_whitenoise`: no
- `use_heroku`: no
- `frontend_pipeline`: None
- `windows`: no
- `editor`: None
- `keep_local_envs_in_vcs`: yes
- `debug`: no

## Removals

### Files/directories to delete
- `docs/` (Sphinx boilerplate)
- `webpack/`, `package.json` (no frontend pipeline)
- `Procfile`, Heroku-specific files
- `CONTRIBUTORS.txt`
- `{{project_slug}}/templates/pages/` (server-rendered page templates)
- `{{project_slug}}/contrib/sites/` migrations (pages app)
- All crispy forms references (templates, settings, requirements)
- All Bootstrap/CSS references
- `gulpfile.js`
- `.idea/` directory

### Code to remove
- Crispy forms from `INSTALLED_APPS` / `THIRD_PARTY_APPS`
- WhiteNoise middleware and config
- `pages` app URL patterns
- Allauth HTML template overrides and account UI URLs
- Template context processors only needed for server-rendered HTML

### Keep
- `templates/` directory (email templates)
- Static files config (Django admin + Swagger UI)
- Media files config (local dev)

## Additions

### New packages
- `djangorestframework-simplejwt` — JWT auth
- `django-filter` — DRF filtering

### New configurations
- JWT settings in `config/settings/base.py` (token lifetimes, DEFAULT_AUTHENTICATION_CLASSES)
- `django-filter` added to DRF `DEFAULT_FILTER_BACKENDS`
- Health check endpoint at `/` (simple 200 response)
- Staging Docker: `docker-compose.staging.yml`, staging settings, staging Traefik config, `.envs/.staging/`

### Auth changes
- Remove allauth from `INSTALLED_APPS` and URL config
- Add simplejwt endpoints (`/api/token/`, `/api/token/refresh/`)
- Keep custom `User` model

## Summary

| Area | Upstream | Fork |
|------|----------|------|
| Prompts | ~20 | ~8 (rest hardcoded) |
| Auth | allauth (HTML UI) | simplejwt (API-only) |
| Templates | Pages, allauth UI, Bootstrap | Email templates only |
| Frontend | Gulp/Webpack options | None |
| CSS | Bootstrap 5 | None |
| Forms | Crispy Forms | None |
| Static files | WhiteNoise option | S3/direct, keep for admin+Swagger |
| API docs | drf-spectacular | Same (included with DRF) |
| Filtering | Not included | django-filter added |
| Docker | local + production | local + staging + production |
| Deployment | Heroku + Docker | Docker only |
| Root URL | Home page template | Health check endpoint |
| Docs | Sphinx boilerplate | Removed |
