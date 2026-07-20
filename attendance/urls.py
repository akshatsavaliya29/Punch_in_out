from django.contrib import admin
from django.urls import path
from punching.views import registerAPIView, loginAPIView, AttendanceAPIView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/register/", registerAPIView.as_view(), name="register"),
    path("api/login/", loginAPIView.as_view(), name="login"),
]

