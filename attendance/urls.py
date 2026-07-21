from django.contrib import admin
from django.urls import path
from punching.views import registerAPIView, loginAPIView, punch_inAPIView, punch_outAPIView, break_inAPIView, break_outAPIView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/register/", registerAPIView.as_view(), name="register"),
    path("api/login/", loginAPIView.as_view(), name="login"),
    path("api/punch_in/", punch_inAPIView.as_view(), name="punch_in"),
    path("api/punch_out/", punch_outAPIView.as_view(), name="punch_out"),
    path("api/break_in/", break_inAPIView.as_view(), name="break_in"),  
    path("api/break_out/", break_outAPIView.as_view(), name="break_out"),
]

