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
