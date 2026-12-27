"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
# from drf_yasg.views import get_schema_view
# from drf_yasg import openapi
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import ( TokenObtainPairView, TokenRefreshView, TokenVerifyView,)
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from debug_toolbar.toolbar import debug_toolbar_urls

# schema_view = get_schema_view(
#    openapi.Info(
#        title="My API Documentation",
#        default_version='v1',
#        description="Django REST Framework API Documentation",
#    ),
#    public=True,
#    #permission_classes=(permissions.AllowAny,),
#)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', obtain_auth_token, name='api_token_auth'),
    # Swagger UI
    #path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger'),
    # ReDoc UI
    #path('redoc/',schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),

     # Swagger UI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'),name='swagger-ui',),
    # ReDoc
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'),name='redoc',),
    # Generate Access and Refresh Tokens
    path('api/jwt-token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # Generate a new Access Token
    path('api/jwt-token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # Verify JWT Token
    path('api/jwt-token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('customerapi/', include('customers.urls')),
    path('viewapis/', include('views_app.urls')),
    path('authapi/', include('auth_app.urls')),
    path('filterapi/', include('filters.urls')),
    path('paginationapi/', include('pagination.urls')),
    path('relationapi/', include('relationship.urls')),
    path('mediaapi/', include('mediaApp.urls')),
    path('throttlingapi/', include('throttling.urls')),
    path('testapi/', include('testing.urls')),
    path('api/', include('API_performance.urls')),
    path('ormapi/', include('ORM_advance.urls')),
    path('cacheapi/', include('caching_app.urls')),
    path('versionapi/', include('api_versioning.urls'))
]+ debug_toolbar_urls()

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
