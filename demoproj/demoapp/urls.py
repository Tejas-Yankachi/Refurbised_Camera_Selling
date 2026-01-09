from django.urls import path

from . import views

app_name = "demoapp"

urlpatterns = [
    path("", views.home, name="home"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
    path("login/", views.puzzle_login, name="login"),
    path("register/", views.register, name="register"),
    path("camera/<slug:slug>/", views.camera_detail, name="camera_detail"),
]

