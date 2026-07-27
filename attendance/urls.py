from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

# from punching.views import registerAPIView, loginAPIView, punch_inAPIView, punch_outAPIView, break_inAPIView, break_outAPIView, refresh_tokenAPIView, working_hoursAPIView


# urlpatterns = [
#     path("admin/", admin.site.urls),
#     path("api/", include("punching.urls")),
# ]


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('punching.urls')),

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    
    # Swagger
    path(
        'swagger/',
        SpectacularSwaggerView.as_view(url_name='schema'),
        name='swagger-ui',
    ),

    # Redoc
    path(
        'redoc/',
        SpectacularRedocView.as_view(url_name='schema'),
        name='schema-redoc'
    ),
]
