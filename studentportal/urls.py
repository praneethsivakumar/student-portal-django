from django.contrib import admin
from django.urls import path
from portal import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("add-student/", views.add_student, name="add_student"),
    path("courses/", views.courses, name="courses"),
    path("contact/", views.contact, name="contact"),
]
