import os

os.environ.setdefault("SECRET_KEY", "test-secret-key-only")
os.environ.setdefault("DB_PASSWORD", "test-db-password")

from .settings import *

# Use SQLite for tests
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "test_db.sqlite3",
    }
}

ELASTIC_APM = {**ELASTIC_APM, "ENABLED": False}
