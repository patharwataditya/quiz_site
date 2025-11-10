def active_users(request):
    return {
        "admin_username": request.session.get("admin_username"),
        "student_username": request.session.get("student_username"),
        "student_full_name": request.session.get("student_full_name"),
    }

