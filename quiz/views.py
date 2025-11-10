import logging

from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .decorators import admin_login_required, student_login_required
from .forms import (
    AdminLoginForm,
    QuestionForm,
    StudentLoginForm,
    StudentRegistrationForm,
    SubjectForm,
)
from .models import Admin, Question, Score, Student, Subject
from .utils import verify_password

logger = logging.getLogger(__name__)


def index(request):
    subjects = Subject.objects.all()
    return render(request, "index.html", {"subjects": subjects})


def admin_login(request):
    if request.session.get("admin_username"):
        return redirect(reverse("admin_dashboard"))

    form = AdminLoginForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            try:
                admin = Admin.objects.get(username__iexact=username)
            except Admin.DoesNotExist:
                admin = None

            if admin and verify_password(admin, password):
                request.session["admin_username"] = admin.username
                messages.success(request, "Welcome admin!")
                return redirect(reverse("admin_dashboard"))

            reason = "user not found" if admin is None else "password mismatch"
            logger.warning("Admin login failed for '%s': %s", username, reason)
            messages.error(request, "Invalid credentials.")
        else:
            logger.warning("Admin login form errors: %s", form.errors.as_json())
            messages.error(request, "Please fix the errors below.")
    return render(request, "admin_login.html", {"form": form})


def admin_logout(request):
    request.session.pop("admin_username", None)
    messages.info(request, "Logged out.")
    return redirect(reverse("index"))


@admin_login_required
def admin_dashboard(request):
    subjects = Subject.objects.all()
    total_questions = Question.objects.count()
    total_students = Student.objects.count()
    return render(
        request,
        "admin_dashboard.html",
        {
            "subjects": subjects,
            "total_questions": total_questions,
            "total_students": total_students,
        },
    )


@admin_login_required
def create_subject(request):
    form = SubjectForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Subject created.")
            return redirect(reverse("admin_dashboard"))
        messages.warning(request, "Please fix the errors below.")
    return render(request, "create_subject.html", {"form": form})


@admin_login_required
def add_question(request):
    subjects = Subject.objects.all()
    if not subjects:
        messages.warning(request, "Create a subject first.")
        return redirect(reverse("create_subject"))

    form = QuestionForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Question added.")
            return redirect(reverse("add_question"))
        messages.error(request, "Please correct the errors below.")
    return render(request, "add_question.html", {"form": form, "subjects": subjects})


@admin_login_required
def list_questions(request):
    subjects = Subject.objects.all()
    subject_id = request.GET.get("subject_id")
    questions_qs = Question.objects.select_related("subject")
    selected_subject_id = ""

    if subject_id:
        try:
            subject = Subject.objects.get(pk=int(subject_id))
            questions_qs = questions_qs.filter(subject=subject)
            selected_subject_id = str(subject.pk)
        except (Subject.DoesNotExist, ValueError):
            messages.warning(request, "Invalid subject filter.")

    questions_qs = questions_qs.order_by("question_id")

    option_styles = {
        "A": {"gradient": "linear-gradient(135deg, #6366f1 0%, #4f46e5 100%)", "border": "#6366f1"},
        "B": {"gradient": "linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%)", "border": "#8b5cf6"},
        "C": {"gradient": "linear-gradient(135deg, #ec4899 0%, #db2777 100%)", "border": "#ec4899"},
        "D": {"gradient": "linear-gradient(135deg, #10b981 0%, #059669 100%)", "border": "#10b981"},
    }

    questions = [
        {
            "question_id": question.question_id,
            "subject_id": question.subject.subject_id,
            "subject_name": question.subject.subject_name,
            "question_text": question.question_text,
            "option_a": question.option_a,
            "option_b": question.option_b,
            "option_c": question.option_c,
            "option_d": question.option_d,
            "correct_option": question.correct_option,
            "options": [
                {
                    "letter": "A",
                    "text": question.option_a,
                    "is_correct": question.correct_option == "A",
                    "gradient": option_styles["A"]["gradient"],
                    "border": option_styles["A"]["border"],
                },
                {
                    "letter": "B",
                    "text": question.option_b,
                    "is_correct": question.correct_option == "B",
                    "gradient": option_styles["B"]["gradient"],
                    "border": option_styles["B"]["border"],
                },
                {
                    "letter": "C",
                    "text": question.option_c,
                    "is_correct": question.correct_option == "C",
                    "gradient": option_styles["C"]["gradient"],
                    "border": option_styles["C"]["border"],
                },
                {
                    "letter": "D",
                    "text": question.option_d,
                    "is_correct": question.correct_option == "D",
                    "gradient": option_styles["D"]["gradient"],
                    "border": option_styles["D"]["border"],
                },
            ],
        }
        for question in questions_qs
    ]

    subjects_map = {str(sub.subject_id): sub.subject_name for sub in subjects}
    subjects_items = sorted(subjects_map.items(), key=lambda item: item[1].lower())

    return render(
        request,
        "list_questions.html",
        {
            "questions": questions,
            "subjects": subjects_map,
            "subjects_items": subjects_items,
            "selected_subject_id": selected_subject_id,
        },
    )


def student_register(request):
    if request.session.get("student_username"):
        return redirect(reverse("student_dashboard"))

    form = StudentRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data["username"]
        full_name = form.cleaned_data["full_name"]
        password = form.cleaned_data["password"]
        Student.objects.create(
            username=username,
            full_name=full_name,
            password_hash=make_password(password),
        )
        messages.success(request, "Registration successful. Please log in.")
        return redirect(reverse("student_login"))
    return render(request, "student_register.html", {"form": form})


def student_login(request):
    if request.session.get("student_username"):
        return redirect(reverse("student_dashboard"))

    form = StudentLoginForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            try:
                student = Student.objects.get(username__iexact=username)
            except Student.DoesNotExist:
                student = None

            if student and verify_password(student, password):
                request.session["student_username"] = student.username
                request.session["student_full_name"] = student.full_name or student.username
                messages.success(request, "Welcome!")
                return redirect(reverse("student_dashboard"))

            reason = "user not found" if student is None else "password mismatch"
            logger.warning("Student login failed for '%s': %s", username, reason)
            messages.error(request, "Invalid credentials.")
        else:
            logger.warning("Student login form errors: %s", form.errors.as_json())
            messages.error(request, "Please fix the errors below.")
    return render(request, "student_login.html", {"form": form})


def student_logout(request):
    request.session.pop("student_username", None)
    request.session.pop("student_full_name", None)
    messages.info(request, "Logged out.")
    return redirect(reverse("index"))


@student_login_required
def student_dashboard(request):
    subjects = Subject.objects.all()
    return render(
        request,
        "student_dashboard.html",
        {"subjects": subjects, "name": request.session.get("student_full_name", "Student")},
    )


@student_login_required
def take_quiz(request, subject_id):
    subject = get_object_or_404(Subject, pk=subject_id)
    question_objs = list(subject.questions.order_by("question_id"))
    if not question_objs:
        messages.warning(request, "No questions available for this subject yet.")
        return redirect(reverse("student_dashboard"))

    quiz_questions = [
        {
            "question_id": question.question_id,
            "question_text": question.question_text,
            "options": [
                {"letter": "A", "text": question.option_a},
                {"letter": "B", "text": question.option_b},
                {"letter": "C", "text": question.option_c},
                {"letter": "D", "text": question.option_d},
            ],
        }
        for question in question_objs
    ]

    if request.method == "POST":
        score = 0
        total = len(question_objs)
        for question in question_objs:
            answer = request.POST.get(f"q_{question.question_id}")
            if answer and answer == question.correct_option:
                score += 1
        percentage = round((score / total) * 100, 2)
        student = get_object_or_404(Student, username=request.session.get("student_username"))
        Score.objects.create(
            student=student,
            subject=subject,
            score=score,
            total=total,
            percentage=percentage,
        )
        messages.info(request, f"You scored {score}/{total} ({percentage}%).")
        return redirect(reverse("scoreboard"))

    return render(
        request,
        "take_quiz.html",
        {
            "subject_name": subject.subject_name,
            "questions": question_objs,
            "quiz_questions": quiz_questions,
            "subject_id": subject.pk,
        },
    )


def scoreboard(request):
    score_rows = (
        Score.objects.select_related("student", "subject")
        .all()
        .order_by("-timestamp")
    )

    scores = [
        {
            "attempt_id": score.attempt_id,
            "student_username": score.student.username,
            "student_full_name": score.student.full_name,
            "subject_name": score.subject.subject_name if score.subject else "Unknown",
            "score": score.score,
            "total": score.total,
            "percentage": score.percentage,
            "timestamp": score.timestamp,
        }
        for score in score_rows
    ]

    student_count = len({row["student_username"] for row in scores})
    subject_count = len({row["subject_name"] for row in scores})

    return render(
        request,
        "scoreboard.html",
        {
            "scores": scores,
            "score_count": len(scores),
            "student_count": student_count,
            "subject_count": subject_count,
        },
    )


def health(request):
    return JsonResponse({"status": "ok"})
