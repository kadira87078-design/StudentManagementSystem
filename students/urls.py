"""URL routes for the students app."""

from django.urls import path

from . import views

app_name = "students"

urlpatterns = [
    path("", views.student_list, name="students"),
    path("add/", views.student_add, name="student_add"),
    path("<int:pk>/edit/", views.student_edit, name="student_edit"),
    path("<int:pk>/delete/", views.student_delete, name="student_delete"),
]
