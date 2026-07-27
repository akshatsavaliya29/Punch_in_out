from django.urls import path
from punching.views import registerAPIView, loginAPIView, refresh_tokenAPIView, punchAPIView, breakAPIView
#working_hoursAPIView

urlpatterns = [
    path("register/", registerAPIView.as_view(), name="register"),
    path("login/", loginAPIView.as_view(), name="login"),
    path("refresh_token/", refresh_tokenAPIView.as_view(), name="refresh_token"),
    path("punch/<str:action>/", punchAPIView.as_view(), name="punch"),
    path("break/<str:action>/", breakAPIView.as_view(), name="break"),
]
