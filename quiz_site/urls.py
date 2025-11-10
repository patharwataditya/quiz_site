from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("", include("quiz.urls")),
    path("django-admin/", admin.site.urls),
]
