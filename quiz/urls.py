from django.urls import path

from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("admin/login/", views.admin_login, name="admin_login"),
    path("admin/logout/", views.admin_logout, name="admin_logout"),
    path("admin/dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("admin/subjects/create/", views.create_subject, name="create_subject"),
    path("admin/questions/add/", views.add_question, name="add_question"),
    path("admin/questions/", views.list_questions, name="list_questions"),
    path("student/register/", views.student_register, name="student_register"),
    path("student/login/", views.student_login, name="student_login"),
    path("student/logout/", views.student_logout, name="student_logout"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
    path("student/quiz/<int:subject_id>/", views.take_quiz, name="take_quiz"),
    path("scoreboard/", views.scoreboard, name="scoreboard"),
    path("health/", views.health, name="health"),
]

