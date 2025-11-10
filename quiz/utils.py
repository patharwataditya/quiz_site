from __future__ import annotations

from django.contrib.auth.hashers import check_password, make_password

try:
    from werkzeug.security import check_password_hash as werkzeug_check
except ImportError:  # pragma: no cover - fallback if Werkzeug missing
    werkzeug_check = None


def verify_password(instance, raw_password: str, *, upgrade: bool = True) -> bool:
    """
    Validate plaintext credentials against Django hashes first, then
    fall back to legacy Werkzeug hashes that were stored by the old Flask app.

    When the fallback succeeds, optionally upgrade the stored password to
    Django's PBKDF2 format so the next login uses the standard path.
    """
    hashed = instance.password_hash or ""

    # First try Django hashes (for any new or already-upgraded accounts)
    if check_password(raw_password, hashed):
        return True

    # Legacy Flask passwords look like "pbkdf2:sha256:..."
    if hashed.startswith("pbkdf2:") and werkzeug_check:
        if werkzeug_check(hashed, raw_password):
            if upgrade:
                instance.password_hash = make_password(raw_password)
                instance.save(update_fields=["password_hash"])
            return True

    return False
