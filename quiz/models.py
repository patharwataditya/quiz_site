import uuid

from django.db import models
from django.utils import timezone


class Admin(models.Model):
    username = models.CharField(max_length=150, primary_key=True)
    password_hash = models.CharField(max_length=255)

    class Meta:
        db_table = "admins"
        ordering = ["username"]

    def __str__(self) -> str:
        return self.username


class Student(models.Model):
    username = models.CharField(max_length=150, primary_key=True)
    password_hash = models.CharField(max_length=255)
    full_name = models.CharField(max_length=255)

    class Meta:
        db_table = "students"
        ordering = ["username"]

    def __str__(self) -> str:
        return self.full_name or self.username


class Subject(models.Model):
    subject_id = models.AutoField(primary_key=True)
    subject_name = models.CharField(max_length=255, unique=True)

    class Meta:
        db_table = "subjects"
        ordering = ["subject_name"]

    def __str__(self) -> str:
        return self.subject_name


class Question(models.Model):
    OPTION_CHOICES = [
        ("A", "Option A"),
        ("B", "Option B"),
        ("C", "Option C"),
        ("D", "Option D"),
    ]

    question_id = models.AutoField(primary_key=True)
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        db_column="subject_id",
        related_name="questions",
    )
    question_text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_option = models.CharField(max_length=1, choices=OPTION_CHOICES)

    class Meta:
        db_table = "questions"
        ordering = ["question_id"]

    def __str__(self) -> str:
        return f"{self.subject.subject_name}: {self.question_text[:50]}"


class Score(models.Model):
    attempt_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        db_column="student_username",
        related_name="scores",
        to_field="username",
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        db_column="subject_id",
        related_name="scores",
    )
    score = models.IntegerField()
    total = models.IntegerField()
    percentage = models.FloatField()
    timestamp = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "scores"
        ordering = ["-timestamp"]

    def __str__(self) -> str:
        return f"{self.student_id} - {self.subject.subject_name} ({self.percentage}%)"

