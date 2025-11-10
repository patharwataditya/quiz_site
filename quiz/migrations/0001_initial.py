import uuid

from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Admin",
            fields=[
                ("username", models.CharField(max_length=150, primary_key=True, serialize=False)),
                ("password_hash", models.CharField(max_length=255)),
            ],
            options={
                "db_table": "admins",
                "ordering": ["username"],
            },
        ),
        migrations.CreateModel(
            name="Student",
            fields=[
                ("username", models.CharField(max_length=150, primary_key=True, serialize=False)),
                ("password_hash", models.CharField(max_length=255)),
                ("full_name", models.CharField(max_length=255)),
            ],
            options={
                "db_table": "students",
                "ordering": ["username"],
            },
        ),
        migrations.CreateModel(
            name="Subject",
            fields=[
                ("subject_id", models.AutoField(primary_key=True, serialize=False)),
                ("subject_name", models.CharField(max_length=255, unique=True)),
            ],
            options={
                "db_table": "subjects",
                "ordering": ["subject_name"],
            },
        ),
        migrations.CreateModel(
            name="Question",
            fields=[
                ("question_id", models.AutoField(primary_key=True, serialize=False)),
                ("question_text", models.TextField()),
                ("option_a", models.CharField(max_length=255)),
                ("option_b", models.CharField(max_length=255)),
                ("option_c", models.CharField(max_length=255)),
                ("option_d", models.CharField(max_length=255)),
                (
                    "correct_option",
                    models.CharField(
                        choices=[("A", "Option A"), ("B", "Option B"), ("C", "Option C"), ("D", "Option D")],
                        max_length=1,
                    ),
                ),
                (
                    "subject",
                    models.ForeignKey(
                        db_column="subject_id",
                        on_delete=models.deletion.CASCADE,
                        related_name="questions",
                        to="quiz.subject",
                    ),
                ),
            ],
            options={
                "db_table": "questions",
                "ordering": ["question_id"],
            },
        ),
        migrations.CreateModel(
            name="Score",
            fields=[
                ("attempt_id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("score", models.IntegerField()),
                ("total", models.IntegerField()),
                ("percentage", models.FloatField()),
                ("timestamp", models.DateTimeField(default=django.utils.timezone.now)),
                (
                    "student",
                    models.ForeignKey(
                        db_column="student_username",
                        on_delete=models.deletion.CASCADE,
                        related_name="scores",
                        to="quiz.student",
                        to_field="username",
                    ),
                ),
                (
                    "subject",
                    models.ForeignKey(
                        db_column="subject_id",
                        on_delete=models.deletion.CASCADE,
                        related_name="scores",
                        to="quiz.subject",
                    ),
                ),
            ],
            options={
                "db_table": "scores",
                "ordering": ["-timestamp"],
            },
        ),
    ]

