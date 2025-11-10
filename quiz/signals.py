from pathlib import Path

from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db.models.signals import post_migrate
from django.dispatch import receiver

from .models import Admin


@receiver(post_migrate)
def ensure_defaults(sender, **kwargs):
    if sender.label != "quiz":
        return

    data_dir = Path(settings.BASE_DIR) / "data"
    data_dir.mkdir(exist_ok=True)

    if not Admin.objects.exists():
        Admin.objects.create(username="admin", password_hash=make_password("admin123"))

