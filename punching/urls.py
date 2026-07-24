from django.urls import path
from punching.views import registerAPIView, loginAPIView, punch_inAPIView, punch_outAPIView, break_inAPIView, break_outAPIView, refresh_tokenAPIView 
#working_hoursAPIView

urlpatterns = [
    path("register/", registerAPIView.as_view(), name="register"),
    path("login/", loginAPIView.as_view(), name="login"),
    path("refresh_token/", refresh_tokenAPIView.as_view(), name="refresh_token"),
    path("punch_in/", punch_inAPIView.as_view(), name="punch_in"),
    path("break_in/", break_inAPIView.as_view(), name="break_in"),
    path("break_out/", break_outAPIView.as_view(), name="break_out"),
    path("punch_out/", punch_outAPIView.as_view(), name="punch_out"),
    #path("working_hours/", working_hoursAPIView.as_view(), name="working_hours"),
]
