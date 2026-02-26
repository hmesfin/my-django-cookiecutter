# API-Focused Cookiecutter Django — Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Fork cookiecutter-django and trim it into an API-only backend template with JWT auth, django-filter, staging Docker, and fewer prompts.

**Architecture:** Clone the upstream repo, then systematically remove frontend/HTML bloat, replace allauth with simplejwt, hardcode preferred options, and add staging infrastructure. Each task modifies a specific layer so changes are isolated and testable.

**Tech Stack:** Cookiecutter (Jinja2 templates), Django 5.2, DRF, simplejwt, drf-spectacular, django-filter, Docker Compose, Traefik, PostgreSQL 16.

---

### Task 1: Clone Upstream and Initialize Repo

**Files:**
- Create: entire repo structure (cloned from upstream)

**Step 1: Clone upstream into the project directory**

```bash
cd /home/hamel/projects/starters/my-django-cookiecutter
# We already have a git repo with the design doc, so clone upstream into a temp dir and move contents
git clone https://github.com/cookiecutter/cookiecutter-django.git /tmp/cc-django-fork
# Copy all upstream files (excluding .git) into our repo
rsync -a --exclude='.git' /tmp/cc-django-fork/ .
rm -rf /tmp/cc-django-fork
```

**Step 2: Verify the clone**

```bash
ls cookiecutter.json hooks/ "{{cookiecutter.project_slug}}"
```

Expected: all three exist.

**Step 3: Commit**

```bash
git add -A
git commit -m "chore: clone upstream cookiecutter-django as base"
```

---

### Task 2: Simplify cookiecutter.json

**Files:**
- Modify: `cookiecutter.json`

**Step 1: Replace cookiecutter.json with simplified version**

Replace the full file with:

```json
{
  "project_name": "My Awesome Project",
  "project_slug": "{{ cookiecutter.project_name.lower()|replace(' ', '_')|replace('-', '_')|replace('.', '_')|trim() }}",
  "description": "Behold My Awesome Project!",
  "author_name": "Daniel Roy Greenfeld",
  "domain_name": "example.com",
  "email": "{{ cookiecutter.author_name.lower() | trim() |replace(' ', '-') }}@{{ cookiecutter.domain_name.lower() | trim() }}",
  "version": "0.1.0",
  "open_source_license": [
    "MIT",
    "BSD",
    "GPLv3",
    "Apache Software License 2.0",
    "Not open source"
  ],
  "timezone": "UTC",
  "postgresql_version": ["16", "18", "17", "15", "14"],
  "use_celery": "n",
  "ci_tool": ["None", "Github", "Gitlab"],
  "username_type": "email",
  "windows": "n",
  "editor": "None",
  "use_docker": "y",
  "cloud_provider": "AWS",
  "mail_service": "Sendgrid",
  "use_async": "y",
  "use_drf": "y",
  "frontend_pipeline": "None",
  "use_mailpit": "y",
  "use_sentry": "y",
  "use_whitenoise": "n",
  "use_heroku": "n",
  "keep_local_envs_in_vcs": "y",
  "debug": "n"
}
```

Note: hardcoded values are still present so Jinja conditionals resolve correctly during generation. They're just no longer prompts (single values vs arrays).

**Step 2: Verify the template still has valid JSON**

```bash
python -c "import json; json.load(open('cookiecutter.json')); print('Valid JSON')"
```

Expected: "Valid JSON"

**Step 3: Commit**

```bash
git add cookiecutter.json
git commit -m "feat: simplify cookiecutter.json to ~8 prompts"
```

---

### Task 3: Remove Frontend/HTML Bloat Files

These files exist inside the `{{cookiecutter.project_slug}}/` template directory.

**Files to delete:**
- Delete: `{{cookiecutter.project_slug}}/webpack/` (entire directory)
- Delete: `{{cookiecutter.project_slug}}/package.json`
- Delete: `{{cookiecutter.project_slug}}/gulpfile.mjs`
- Delete: `{{cookiecutter.project_slug}}/docs/` (entire Sphinx docs directory)
- Delete: `{{cookiecutter.project_slug}}/docker-compose.docs.yml`
- Delete: `{{cookiecutter.project_slug}}/.readthedocs.yml`
- Delete: `{{cookiecutter.project_slug}}/CONTRIBUTORS.txt`
- Delete: `{{cookiecutter.project_slug}}/Procfile`
- Delete: `{{cookiecutter.project_slug}}/bin/` (Heroku post_compile)
- Delete: `{{cookiecutter.project_slug}}/.idea/` (PyCharm configs)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/pages/` (home.html, about.html)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/allauth/` (entire directory)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/users/` (HTML user templates)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/account/` (allauth account templates)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/base.html`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/403.html`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/403_csrf.html`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/404.html`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/500.html`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/static/css/project.css`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/static/sass/` (entire directory)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/static/js/project.js`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/static/js/vendors.js`
- Delete: `{{cookiecutter.project_slug}}/compose/local/node/` (Node Dockerfile)
- Delete: `{{cookiecutter.project_slug}}/.travis.yml`
- Delete: `{{cookiecutter.project_slug}}/.drone.yml`

**Step 1: Remove all the bloat files**

```bash
TMPL="{{cookiecutter.project_slug}}"

# Frontend pipeline
rm -rf "$TMPL/webpack" "$TMPL/package.json" "$TMPL/gulpfile.mjs"

# Docs
rm -rf "$TMPL/docs" "$TMPL/docker-compose.docs.yml" "$TMPL/.readthedocs.yml"

# Heroku
rm -rf "$TMPL/Procfile" "$TMPL/bin"

# Misc
rm -rf "$TMPL/CONTRIBUTORS.txt" "$TMPL/.idea"

# HTML templates (keep templates/ dir itself for email templates)
rm -rf "$TMPL/$TMPL/templates/pages"
rm -rf "$TMPL/$TMPL/templates/allauth"
rm -rf "$TMPL/$TMPL/templates/users"
rm -rf "$TMPL/$TMPL/templates/account"
rm -f "$TMPL/$TMPL/templates/base.html"
rm -f "$TMPL/$TMPL/templates/403.html"
rm -f "$TMPL/$TMPL/templates/403_csrf.html"
rm -f "$TMPL/$TMPL/templates/404.html"
rm -f "$TMPL/$TMPL/templates/500.html"

# Static bloat (keep favicons and fonts)
rm -f "$TMPL/$TMPL/static/css/project.css"
rm -rf "$TMPL/$TMPL/static/sass"
rm -f "$TMPL/$TMPL/static/js/project.js"
rm -f "$TMPL/$TMPL/static/js/vendors.js"

# Node Docker
rm -rf "$TMPL/compose/local/node"

# Unused CI
rm -f "$TMPL/.travis.yml" "$TMPL/.drone.yml"
```

**Step 2: Verify templates/ dir still exists (for email templates)**

```bash
ls "{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/"
```

Expected: directory exists (may be empty — that's OK, email templates will be added by user per-project).

**Step 3: Create a .gitkeep in the templates dir so it's preserved**

```bash
touch "{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/templates/.gitkeep"
```

**Step 4: Commit**

```bash
git add -A
git commit -m "feat: remove frontend/HTML/docs/Heroku bloat files"
```

---

### Task 4: Remove Allauth, Add SimpleJWT — Settings

**Files:**
- Modify: `{{cookiecutter.project_slug}}/config/settings/base.py`
- Modify: `{{cookiecutter.project_slug}}/config/settings/local.py`
- Modify: `{{cookiecutter.project_slug}}/config/settings/production.py`
- Modify: `{{cookiecutter.project_slug}}/config/settings/test.py`

**Step 1: Modify base.py**

In `THIRD_PARTY_APPS`, replace:
```python
    "crispy_forms",
    "crispy_bootstrap5",
    "allauth",
    "allauth.account",
    "allauth.mfa",
    "allauth.socialaccount",
```
with:
```python
    "django_filters",
```

Note: `rest_framework`, `corsheaders`, `drf_spectacular` remain (they're inside the `use_drf` conditional which is always true now but keep the conditional for template integrity).

Remove `MIGRATION_MODULES` line (no more sites contrib override needed):
```python
MIGRATION_MODULES = {"sites": "{{ cookiecutter.project_slug }}.contrib.sites.migrations"}
```

In `AUTHENTICATION_BACKENDS`, replace:
```python
AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
]
```
with:
```python
AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",
]
```

Remove `LOGIN_REDIRECT_URL` and `LOGIN_URL` (API-only, no redirects).

In `MIDDLEWARE`, remove:
```python
    "allauth.account.middleware.AccountMiddleware",
```

In `TEMPLATES` `context_processors`, remove:
```python
                "{{cookiecutter.project_slug}}.users.context_processors.allauth_settings",
```

Remove the entire crispy forms section:
```python
CRISPY_TEMPLATE_PACK = "bootstrap5"
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
```

Remove the entire `django-allauth` section (lines starting with `ACCOUNT_ALLOW_REGISTRATION` through `SOCIALACCOUNT_FORMS`).

Remove the `DJANGO_ADMIN_FORCE_ALLAUTH` setting.

In the `REST_FRAMEWORK` dict, replace auth classes:
```python
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.TokenAuthentication",
    ),
```
with:
```python
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ),
    "DEFAULT_FILTER_BACKENDS": (
        "django_filters.rest_framework.DjangoFilterBackend",
    ),
```

After the `SPECTACULAR_SETTINGS` block, add JWT settings:
```python
# django-rest-framework-simplejwt
# -------------------------------------------------------------------------------
from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=30),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}
```

Also remove `"rest_framework.authtoken"` from `THIRD_PARTY_APPS` (we're using JWT, not token auth).

Remove `FORM_RENDERER` setting (no forms in API-only).

Remove `django.contrib.sites` from `DJANGO_APPS` (no longer needed without allauth). Also remove `SITE_ID = 1`.

**Step 2: Modify local.py**

Remove the `WhiteNoise` conditional section (lines 50-56).

Remove the `Webpack` conditional section (lines 117-120).

Remove the `frontend_pipeline` conditionals in the Docker internal IPs section (lines 82-89 about node container).

Remove the `windows` conditional section (lines 90-98 about RunServerPlus).

**Step 3: Modify production.py**

Remove `ACCOUNT_EMAIL_SUBJECT_PREFIX` line (allauth setting).

Remove `DJANGO_ADMIN_FORCE_ALLAUTH` references if any.

Remove all frontend_pipeline conditionals (Django Compressor section, Webpack section).

Remove all WhiteNoise conditionals from STORAGES.

Remove all cloud provider options except AWS from STORAGES (we hardcode AWS).

Simplify the STORAGES block to just the AWS without WhiteNoise case:
```python
STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "location": "media",
            "file_overwrite": False,
        },
    },
    "staticfiles": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "location": "static",
            "default_acl": "public-read",
        },
    },
}
```

Remove all GCP/Azure/None cloud provider conditionals. Keep only AWS.

Simplify mail service to just Sendgrid (remove all other mail service conditionals).

Remove Collectfasta conditional (it was for whitenoise=n case, but simplify).

Remove `ACCOUNT_EMAIL_SUBJECT_PREFIX` (allauth).

**Step 4: Modify test.py**

Remove the Webpack conditional (lines 38-41).

No other changes needed.

**Step 5: Commit**

```bash
git add -A
git commit -m "feat: replace allauth with simplejwt, add django-filter, remove frontend conditionals"
```

---

### Task 5: Update URLs — Health Check + JWT Endpoints

**Files:**
- Modify: `{{cookiecutter.project_slug}}/config/urls.py`

**Step 1: Rewrite urls.py**

Replace the full file with:

```python
from django.conf import settings
from django.conf.urls.static import static
{%- if cookiecutter.use_async == 'y' %}
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
{%- endif %}
from django.contrib import admin
from django.http import JsonResponse
from django.urls import include
from django.urls import path
from drf_spectacular.views import SpectacularAPIView
from drf_spectacular.views import SpectacularSwaggerView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView


def health_check(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    # Health check
    path("", health_check, name="health-check"),
    # Django Admin
    path(settings.ADMIN_URL, admin.site.urls),
    # API
    path("api/", include("config.api_router")),
    # JWT auth
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # API docs
    path("api/schema/", SpectacularAPIView.as_view(), name="api-schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="api-schema"),
        name="api-docs",
    ),
    # Media files
    *static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT),
]
{%- if cookiecutter.use_async == 'y' %}
if settings.DEBUG:
    # Static file serving when using Gunicorn + Uvicorn for local web socket development
    urlpatterns += staticfiles_urlpatterns()
{%- endif %}

if settings.DEBUG:
    urlpatterns += [
        path(
            "400/",
            lambda r: __import__("django.views.defaults", fromlist=["bad_request"]).bad_request(r, Exception("Bad Request!")),
        ),
        path(
            "403/",
            lambda r: __import__("django.views.defaults", fromlist=["permission_denied"]).permission_denied(r, Exception("Permission Denied")),
        ),
        path(
            "404/",
            lambda r: __import__("django.views.defaults", fromlist=["page_not_found"]).page_not_found(r, Exception("Page not Found")),
        ),
        path("500/", lambda r: __import__("django.views.defaults", fromlist=["server_error"]).server_error(r)),
    ]
    if "debug_toolbar" in settings.INSTALLED_APPS:
        import debug_toolbar

        urlpatterns = [
            path("__debug__/", include(debug_toolbar.urls)),
            *urlpatterns,
        ]
```

Note: Removed `TemplateView` imports, home/about pages, allauth URLs, DRF token auth. Added JWT endpoints and health check. Kept debug error pages (simplified). Removed `use_drf` conditionals since it's always true.

**Step 2: Commit**

```bash
git add -A
git commit -m "feat: replace home page with health check, add JWT endpoints"
```

---

### Task 6: Clean Up Users App

**Files:**
- Modify: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/views.py` (remove HTML views)
- Modify: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/urls.py` (remove HTML URL patterns)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/adapters.py`
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/context_processors.py`
- Modify: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/forms.py` (remove allauth forms, keep admin forms)
- Modify: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/models.py` (update get_absolute_url)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/tests/test_views.py` (HTML view tests)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/tests/test_forms.py` (allauth form tests)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/tests/test_urls.py` (HTML URL tests)
- Delete: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/contrib/` (sites migrations)

**Step 1: Delete files that are no longer needed**

```bash
TMPL="{{cookiecutter.project_slug}}"
rm -f "$TMPL/$TMPL/users/adapters.py"
rm -f "$TMPL/$TMPL/users/context_processors.py"
rm -f "$TMPL/$TMPL/users/views.py"
rm -f "$TMPL/$TMPL/users/urls.py"
rm -f "$TMPL/$TMPL/users/tests/test_views.py"
rm -f "$TMPL/$TMPL/users/tests/test_forms.py"
rm -f "$TMPL/$TMPL/users/tests/test_urls.py"
rm -rf "$TMPL/$TMPL/contrib"
```

**Step 2: Rewrite forms.py (keep only admin forms)**

```python
from django.contrib.auth import forms as admin_forms
from django.forms import EmailField
from django.utils.translation import gettext_lazy as _

from .models import User


class UserAdminChangeForm(admin_forms.UserChangeForm):
    class Meta(admin_forms.UserChangeForm.Meta):  # type: ignore[name-defined]
        model = User
        field_classes = {"email": EmailField}


class UserAdminCreationForm(admin_forms.AdminUserCreationForm):
    """
    Form for User Creation in the Admin Area.
    """

    class Meta(admin_forms.UserCreationForm.Meta):  # type: ignore[name-defined]
        model = User
        fields = ("email",)
        field_classes = {"email": EmailField}
        error_messages = {
            "email": {"unique": _("This email has already been taken.")},
        }
```

Note: Removed allauth SignupForm imports and classes. Hardcoded for email username_type (no Jinja conditional needed since we hardcode it).

**Step 3: Update models.py (remove get_absolute_url referencing HTML view)**

Remove `from django.urls import reverse` and the `get_absolute_url` method entirely (no HTML detail view in API-only). Or replace it to point to the API:

```python
{%- if cookiecutter.username_type == "email" %}
from typing import ClassVar

{% endif -%}
from django.contrib.auth.models import AbstractUser
from django.db.models import CharField
{%- if cookiecutter.username_type == "email" %}
from django.db.models import EmailField
{%- endif %}
from django.utils.translation import gettext_lazy as _
{%- if cookiecutter.username_type == "email" %}

from .managers import UserManager
{%- endif %}


class User(AbstractUser):
    """
    Default custom user model for {{cookiecutter.project_name}}.
    """

    # First and last name do not cover name patterns around the globe
    name = CharField(_("Name of User"), blank=True, max_length=255)
    first_name = None  # type: ignore[assignment]
    last_name = None  # type: ignore[assignment]
    {%- if cookiecutter.username_type == "email" %}
    email = EmailField(_("email address"), unique=True)
    username = None  # type: ignore[assignment]

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects: ClassVar[UserManager] = UserManager()
    {%- endif %}
```

**Step 4: Update config/urls.py to remove users/ HTML URL include**

Already handled in Task 5 — the users HTML URL include was removed.

**Step 5: Update config/settings/base.py to remove LOGIN_REDIRECT_URL reference to users:redirect**

Already handled in Task 4.

**Step 6: Commit**

```bash
git add -A
git commit -m "feat: strip allauth from users app, keep admin forms and API views"
```

---

### Task 7: Update Requirements

**Files:**
- Modify: `{{cookiecutter.project_slug}}/requirements/base.txt`
- Modify: `{{cookiecutter.project_slug}}/requirements/local.txt`
- Modify: `{{cookiecutter.project_slug}}/requirements/production.txt`

**Step 1: Modify base.txt**

Remove:
```
django-allauth[mfa]==65.14.3
django-crispy-forms==2.5
crispy-bootstrap5==2025.6
```

Add:
```
djangorestframework-simplejwt==5.5.0  # https://github.com/jazzband/djangorestframework-simplejwt
django-filter==25.1  # https://github.com/carltongibson/django-filter
```

Remove all `frontend_pipeline` conditionals (Django Compressor, Webpack).

Remove `whitenoise` conditional.

**Step 2: Modify local.txt**

Remove Sphinx/sphinx-autobuild lines:
```
sphinx==9.1.0
sphinx-autobuild==2025.8.25
```

Remove `djlint` (no HTML templates to lint):
```
djlint==1.36.4
```

**Step 3: Modify production.txt**

Remove all cloud provider conditionals except AWS. Hardcode:
```
django-storages[s3]==1.14.6
```

Remove all mail service conditionals. Hardcode:
```
django-anymail[sendgrid]==14.0
```

Remove Collectfasta line (not needed with our setup).

Remove whitenoise conditional.

Remove windows/heroku conditionals.

**Step 4: Commit**

```bash
git add -A
git commit -m "feat: update requirements — simplejwt, django-filter, remove allauth/crispy"
```

---

### Task 8: Update pyproject.toml

**Files:**
- Modify: `{{cookiecutter.project_slug}}/pyproject.toml`

**Step 1: Remove djlint config**

Remove the entire `[tool.djlint]`, `[tool.djlint.css]`, and `[tool.djlint.js]` sections.

**Step 2: Remove Gulp/Webpack norecursedirs conditional**

Remove:
```
{%- if cookiecutter.frontend_pipeline == 'Gulp' %}
norecursedirs = [ "node_modules" ]
{%- endif %}
```

**Step 3: Commit**

```bash
git add -A
git commit -m "feat: remove djlint and frontend pipeline config from pyproject.toml"
```

---

### Task 9: Update post_gen_project.py Hook

**Files:**
- Modify: `hooks/post_gen_project.py`

**Step 1: Simplify the hook**

Remove all functions and logic related to:
- `remove_pycharm_files()` (no PyCharm files to remove)
- `remove_heroku_files()` (no Heroku files)
- `remove_gulp_files()`, `remove_webpack_files()`, `remove_vendors_js()`, `remove_project_css()` (no frontend)
- `handle_js_runner()` (no JS runner)
- `remove_packagejson_file()`, `update_package_json()` (no package.json)
- `remove_prettier_pre_commit()` (no prettier)
- `remove_sass_files()` (no sass)
- `remove_node_dockerfile()` (no node Docker)
- `remove_nginx_docker_files()` (cloud_provider is always AWS)
- `remove_drf_starter_files()` (DRF is always enabled)
- `remove_async_files()` (async is always enabled)
- All CI tool removals except the ones we support (keep Github, Gitlab removal logic)
- `remove_custom_user_manager_files()` (username_type is always email)
- Heroku/Docker choice logic (Docker is always yes)
- WhiteNoise references
- Frontend pipeline references

Simplify `main()` to only handle:
- License file cleanup
- CI tool cleanup (Travis, Drone always removed; Github/Gitlab conditional)
- Celery file cleanup (conditional — user chooses)
- Setting flags in envs/settings
- Docker utility removal
- AWS dockerfile (always keep)
- Setup dependencies

**Step 2: Commit**

```bash
git add hooks/post_gen_project.py
git commit -m "feat: simplify post_gen_project.py hook for API-only template"
```

---

### Task 10: Update pre-commit Config

**Files:**
- Modify: `{{cookiecutter.project_slug}}/.pre-commit-config.yaml`

**Step 1: Read the current pre-commit config and remove djlint hook if present**

Remove any `djlint` repo/hook entries.
Remove any `prettier` repo/hook entries (already handled by hook but double-check the template).

**Step 2: Commit**

```bash
git add -A
git commit -m "feat: remove djlint and prettier from pre-commit config"
```

---

### Task 11: Add Staging Docker Configuration

**Files:**
- Create: `{{cookiecutter.project_slug}}/docker-compose.staging.yml`
- Create: `{{cookiecutter.project_slug}}/compose/staging/traefik/traefik.yml`
- Create: `{{cookiecutter.project_slug}}/compose/staging/traefik/Dockerfile`
- Create: `{{cookiecutter.project_slug}}/.envs/.staging/.django`
- Create: `{{cookiecutter.project_slug}}/.envs/.staging/.postgres`
- Modify: `{{cookiecutter.project_slug}}/config/settings/production.py` (staging reuses production settings)

**Step 1: Create docker-compose.staging.yml**

Based on `docker-compose.production.yml` but with staging-specific names and no TLS (staging often runs behind a separate proxy or uses self-signed):

```yaml
volumes:
  staging_postgres_data: {}
  staging_postgres_data_backups: {}
  staging_traefik: {}
  {%- if cookiecutter.use_celery == 'y' %}
  staging_redis_data: {}
  {%- endif %}

services:
  django:{% if cookiecutter.use_celery == 'y' %} &django{% endif %}
    build:
      context: .
      dockerfile: ./compose/production/django/Dockerfile
    image: {{ cookiecutter.project_slug }}_staging_django
    depends_on:
      - postgres
      - redis
    env_file:
      - ./.envs/.staging/.django
      - ./.envs/.staging/.postgres
    command: /start

  postgres:
    build:
      context: .
      dockerfile: ./compose/production/postgres/Dockerfile
    image: {{ cookiecutter.project_slug }}_staging_postgres
    volumes:
      {%- if cookiecutter.postgresql_version|int >= 18 %}
      - staging_postgres_data:/var/lib/postgresql/{{ cookiecutter.postgresql_version }}/docker
      {%- else %}
      - staging_postgres_data:/var/lib/postgresql/data
      {%- endif %}
      - staging_postgres_data_backups:/backups
    env_file:
      - ./.envs/.staging/.postgres

  traefik:
    build:
      context: .
      dockerfile: ./compose/staging/traefik/Dockerfile
    image: {{ cookiecutter.project_slug }}_staging_traefik
    depends_on:
      - django
    volumes:
      - staging_traefik:/etc/traefik/acme
    ports:
      - '0.0.0.0:80:80'
      - '0.0.0.0:443:443'
      {%- if cookiecutter.use_celery == 'y' %}
      - '0.0.0.0:5555:5555'
      {%- endif %}

  redis:
    image: docker.io/redis:7.2
    {%- if cookiecutter.use_celery == 'y' %}
    volumes:
      - staging_redis_data:/data
    {%- endif %}

  {%- if cookiecutter.use_celery == 'y' %}

  celeryworker:
    <<: *django
    image: {{ cookiecutter.project_slug }}_staging_celeryworker
    command: /start-celeryworker

  celerybeat:
    <<: *django
    image: {{ cookiecutter.project_slug }}_staging_celerybeat
    command: /start-celerybeat

  flower:
    <<: *django
    image: {{ cookiecutter.project_slug }}_staging_flower
    command: /start-flower
  {%- endif %}

  awscli:
    build:
      context: .
      dockerfile: ./compose/production/aws/Dockerfile
    env_file:
      - ./.envs/.staging/.django
    volumes:
      - staging_postgres_data_backups:/backups:z
```

**Step 2: Create staging Traefik config**

`compose/staging/traefik/traefik.yml` — same as production but with staging domain and Let's Encrypt staging server:

```yaml
log:
  level: INFO

entryPoints:
  web:
    address: ':80'
    http:
      redirections:
        entryPoint:
          to: web-secure

  web-secure:
    address: ':443'
  {%- if cookiecutter.use_celery == 'y' %}

  flower:
    address: ':5555'
  {%- endif %}

certificatesResolvers:
  letsencrypt:
    acme:
      email: '{{ cookiecutter.email }}'
      storage: /etc/traefik/acme/acme.json
      # Use Let's Encrypt staging server for staging environment
      caServer: https://acme-staging-v02.api.letsencrypt.org/directory
      httpChallenge:
        entryPoint: web

http:
  routers:
    web-secure-router:
      rule: 'Host(`staging.{{ cookiecutter.domain_name }}`)'
      entryPoints:
        - web-secure
      middlewares:
        - csrf
      service: django
      tls:
        certResolver: letsencrypt
    {%- if cookiecutter.use_celery == 'y' %}

    flower-secure-router:
      rule: 'Host(`staging.{{ cookiecutter.domain_name }}`)'
      entryPoints:
        - flower
      service: flower
      tls:
        certResolver: letsencrypt
    {%- endif %}

  middlewares:
    csrf:
      headers:
        hostsProxyHeaders: ['X-CSRFToken']

  services:
    django:
      loadBalancer:
        servers:
          - url: http://django:5000
    {%- if cookiecutter.use_celery == 'y' %}

    flower:
      loadBalancer:
        servers:
          - url: http://flower:5555
    {%- endif %}

providers:
  file:
    filename: /etc/traefik/traefik.yml
    watch: true
```

**Step 3: Create staging Traefik Dockerfile**

`compose/staging/traefik/Dockerfile`:

```dockerfile
FROM docker.io/traefik:3.6.9
RUN mkdir -p /etc/traefik/acme \
  && touch /etc/traefik/acme/acme.json \
  && chmod 600 /etc/traefik/acme/acme.json
COPY ./compose/staging/traefik/traefik.yml /etc/traefik
```

**Step 4: Create staging env files**

`.envs/.staging/.django` — copy from production template:

```
# General
# ------------------------------------------------------------------------------
DJANGO_SETTINGS_MODULE=config.settings.production
DJANGO_SECRET_KEY=!!!SET DJANGO_SECRET_KEY!!!
DJANGO_ADMIN_URL=!!!SET DJANGO_ADMIN_URL!!!
DJANGO_ALLOWED_HOSTS=staging.{{ cookiecutter.domain_name }}

# Security
# ------------------------------------------------------------------------------
DJANGO_SECURE_SSL_REDIRECT=False

# Email
# ------------------------------------------------------------------------------
DJANGO_SERVER_EMAIL=

SENDGRID_API_KEY=
SENDGRID_GENERATE_MESSAGE_ID=True
SENDGRID_MERGE_FIELD_FORMAT=None

# AWS
# ------------------------------------------------------------------------------
DJANGO_AWS_ACCESS_KEY_ID=
DJANGO_AWS_SECRET_ACCESS_KEY=
DJANGO_AWS_STORAGE_BUCKET_NAME=

# Gunicorn
# ------------------------------------------------------------------------------
WEB_CONCURRENCY=4
{% if cookiecutter.use_sentry == 'y' %}
# Sentry
# ------------------------------------------------------------------------------
SENTRY_DSN=
SENTRY_ENVIRONMENT=staging
{% endif %}
# Redis
# ------------------------------------------------------------------------------
REDIS_URL=redis://redis:6379/0
{% if cookiecutter.use_celery == 'y' %}
# Celery
# ------------------------------------------------------------------------------

# Flower
CELERY_FLOWER_USER=!!!SET CELERY_FLOWER_USER!!!
CELERY_FLOWER_PASSWORD=!!!SET CELERY_FLOWER_PASSWORD!!!
{% endif %}
```

`.envs/.staging/.postgres` — copy from production template:

```
# PostgreSQL
# ------------------------------------------------------------------------------
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB={{ cookiecutter.project_slug }}
POSTGRES_USER=!!!SET POSTGRES_USER!!!
POSTGRES_PASSWORD=!!!SET POSTGRES_PASSWORD!!!
```

**Step 5: Update post_gen_project.py to set flags in staging env files too**

Add staging env file flag setting in the `set_flags_in_envs` function.

**Step 6: Commit**

```bash
git add -A
git commit -m "feat: add staging Docker configuration with Traefik and env files"
```

---

### Task 12: Update User Tests for API-Only

**Files:**
- Modify: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/tests/test_admin.py` (may reference allauth)
- Modify: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/tests/test_models.py` (may reference get_absolute_url)
- Review: `{{cookiecutter.project_slug}}/{{cookiecutter.project_slug}}/users/tests/api/` (should be fine, keep as-is)

**Step 1: Read and update test_admin.py**

Check for allauth references and remove them. The admin tests should work with our simplified forms.

**Step 2: Update test_models.py**

Remove test for `get_absolute_url` if it references HTML views. If it tests the API URL, keep it.

**Step 3: Verify API tests are unchanged**

The `users/tests/api/test_views.py` and `test_urls.py` should work as-is since they test DRF views.

**Step 4: Commit**

```bash
git add -A
git commit -m "feat: update user tests for API-only template"
```

---

### Task 13: Clean Up Remaining Jinja Conditionals

**Files:**
- All template files that still have now-unnecessary conditionals

**Step 1: Search for dead conditionals**

Search all template files for conditionals that are now always true or always false:
- `cookiecutter.use_docker` — always "y", remove the `if` and keep the "y" branch
- `cookiecutter.use_drf` — always "y", remove the `if` and keep the "y" branch
- `cookiecutter.use_async` — always "y", remove the `if` and keep the "y" branch
- `cookiecutter.use_mailpit` — always "y"
- `cookiecutter.use_sentry` — always "y"
- `cookiecutter.cloud_provider` — always "AWS"
- `cookiecutter.mail_service` — always "Sendgrid"
- `cookiecutter.use_whitenoise` — always "n", remove the `if` and discard the block
- `cookiecutter.use_heroku` — always "n"
- `cookiecutter.frontend_pipeline` — always "None"
- `cookiecutter.windows` — always "n"
- `cookiecutter.editor` — always "None"
- `cookiecutter.username_type` — always "email"

Go through each file and collapse these conditionals. Keep conditionals for:
- `cookiecutter.use_celery` (varies per project)
- `cookiecutter.ci_tool` (varies per project)
- `cookiecutter.open_source_license` (varies per project)
- `cookiecutter.postgresql_version` (varies per project)

This is a large find-and-replace task. Do it file by file across:
- `config/settings/base.py`, `local.py`, `production.py`, `test.py`
- `config/urls.py`
- `docker-compose.local.yml`, `docker-compose.production.yml`, `docker-compose.staging.yml`
- `compose/production/django/Dockerfile`
- `compose/production/traefik/traefik.yml`
- `.envs/` files
- `requirements/` files
- `hooks/post_gen_project.py`
- Any other files with Jinja conditionals

**Step 2: Verify no broken Jinja syntax**

```bash
# Quick check: all opening tags have closing tags
grep -rn "{%- if\|{% if" "{{cookiecutter.project_slug}}/" | wc -l
grep -rn "{%- endif\|{% endif" "{{cookiecutter.project_slug}}/" | wc -l
```

Counts should match.

**Step 3: Commit**

```bash
git add -A
git commit -m "feat: collapse hardcoded Jinja conditionals, keep only variable ones"
```

---

### Task 14: Test Generation End-to-End

**Step 1: Install cookiecutter if not available**

```bash
pip install cookiecutter
```

**Step 2: Generate a test project with defaults**

```bash
cd /tmp
cookiecutter /home/hamel/projects/starters/my-django-cookiecutter --no-input
```

**Step 3: Verify generated project structure**

```bash
cd /tmp/my_awesome_project
# Check key files exist
ls config/settings/base.py config/urls.py docker-compose.local.yml docker-compose.staging.yml
# Check allauth is NOT present
grep -r "allauth" . && echo "FAIL: allauth still present" || echo "PASS: no allauth"
# Check simplejwt IS present
grep -r "simplejwt" . && echo "PASS: simplejwt present" || echo "FAIL: no simplejwt"
# Check crispy is NOT present
grep -r "crispy" . && echo "FAIL: crispy still present" || echo "PASS: no crispy"
# Check health check endpoint
grep "health-check" config/urls.py && echo "PASS: health check present" || echo "FAIL: no health check"
# Check django-filter
grep "django_filters" config/settings/base.py && echo "PASS: django-filter present" || echo "FAIL: no django-filter"
```

**Step 4: Generate with Celery enabled**

```bash
cd /tmp
rm -rf my_awesome_project
cookiecutter /home/hamel/projects/starters/my-django-cookiecutter --no-input use_celery=y
cd my_awesome_project
ls config/celery_app.py && echo "PASS: celery present" || echo "FAIL: no celery"
```

**Step 5: Fix any issues found, commit fixes**

```bash
git add -A
git commit -m "fix: address issues found during end-to-end generation test"
```

---

### Task 15: Final Cleanup and README

**Files:**
- Modify: top-level `README.md` (the cookiecutter repo's README, not the generated project's)

**Step 1: Update the top-level README to describe this fork**

Brief description of what this fork changes from upstream, and the reduced set of prompts.

**Step 2: Commit**

```bash
git add README.md
git commit -m "docs: update README for API-focused fork"
```
