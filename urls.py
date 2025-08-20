from django.http import HttpResponse
from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Home page
def home(request):
    return HttpResponse(
        'Welcome to Company Management API.<br>'
        'Go to <a href="/api/">/api/</a> for endpoints.<br>'
        'Swagger Docs: <a href="/swagger/">/swagger/</a><br>'
        'ReDoc Docs: <a href="/redoc/">/redoc/</a>'
    )

# Swagger/Redoc schema setup
schema_view = get_schema_view(
    openapi.Info(
        title="Company Management API",
        default_version="v1",
        description="API documentation for Company → Branch → Building → Floor → Room",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),

    # docs
    re_path(r'^swagger/$', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    re_path(r'^redoc/$', schema_view.with_ui('redoc', cache_timeout=0), name='redoc-ui'),
]
