from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse


def admin_login_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.session.get("admin_username"):
            messages.warning(request, "Please log in as admin.")
            return redirect(reverse("admin_login"))
        return view_func(request, *args, **kwargs)

    return _wrapped


def student_login_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.session.get("student_username"):
            messages.warning(request, "Please log in as a student.")
            return redirect(reverse("student_login"))
        return view_func(request, *args, **kwargs)

    return _wrapped

