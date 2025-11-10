from django.contrib import admin

from .models import Admin, Question, Score, Student, Subject


@admin.register(Admin)
class AdminAdmin(admin.ModelAdmin):
    list_display = ("username",)
    search_fields = ("username",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("username", "full_name")
    search_fields = ("username", "full_name")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("subject_name",)
    search_fields = ("subject_name",)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_id", "subject", "correct_option")
    list_filter = ("subject",)
    search_fields = ("question_text",)


@admin.register(Score)
class ScoreAdmin(admin.ModelAdmin):
    list_display = ("attempt_id", "student", "subject", "score", "total", "percentage", "timestamp")
    list_filter = ("subject", "timestamp")
    search_fields = ("student__username", "subject__subject_name")

