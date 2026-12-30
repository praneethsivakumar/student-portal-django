# The project-level URL configuration currently maps all portal pages.
# This file is kept for an optional app-level URL configuration.
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("add-student/", views.add_student, name="add_student"),
    path("courses/", views.courses, name="courses"),
    path("contact/", views.contact, name="contact"),
]
