from django.contrib import admin
from django.urls import path, include
from .views import *
urlpatterns = [
    path("registrate/", register.as_view(), name="registrate"),
    path("login/", LOginApiview.as_view(), name="Login"),
    path("refresh/", RefreshTokenApiView.as_view(), name="refreshtoken"),
    path("logout/", LOgoutApiview.as_view(), name="login")
]