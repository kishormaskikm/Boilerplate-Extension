import os

def create_django_backend(project_name: str):
    if not project_name:
        return "❌ project_name is required"

    base_path = os.path.join(os.getcwd(), project_name)

    if os.path.exists(base_path):
        return f"❌ Project '{project_name}' already exists."

    folders = [
        "app",
        "app/api",
        "app/models",
        "app/views",
        "app/serializers",
        "app/urls",
        "core"
    ]

    for folder in folders:
        os.makedirs(os.path.join(base_path, folder), exist_ok=True)

    files = {
        "app/__init__.py": "",
        "app/api/__init__.py": "",
        "app/models/__init__.py": "",
        "app/views/__init__.py": "",
        "app/serializers/__init__.py": "",
        "app/urls/__init__.py": "",
        "app/urls/urls.py": """\
from django.urls import path
from app.views import health

urlpatterns = [
    path("health/", health.health_check),
]
""",
        "app/views/health.py": """\
from django.http import JsonResponse

def health_check(request):
    return JsonResponse({"status": "ok"})
""",
        "core/settings.py": f"""\
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "change-me-in-production"
DEBUG = True
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "rest_framework",
    "app",
]

ROOT_URLCONF = "app.urls.urls"
DATABASES = {{
    "default": {{
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }}
}}
""",
        "core/__init__.py": "",
        "manage.py": f"""\
#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__":
    main()
""",
        "requirements.txt": "django\ndjangorestframework\n",
        ".gitignore": "__pycache__\n*.pyc\n.env\ndb.sqlite3\n",
        ".env.example": "DEBUG=True\nSECRET_KEY=your-secret-key\n",
        "README.md": f"# {project_name}\n\nDjango backend boilerplate\n"
    }

    for file_path, content in files.items():
        full_path = os.path.join(base_path, file_path)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

    return f"✅ Django backend boilerplate '{project_name}' created successfully at {base_path}"