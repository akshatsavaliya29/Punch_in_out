from django.contrib import admin
from django.urls import include, path
# from punching.views import registerAPIView, loginAPIView, punch_inAPIView, punch_outAPIView, break_inAPIView, break_outAPIView, refresh_tokenAPIView, working_hoursAPIView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("punching.urls")),
]

