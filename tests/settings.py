"""A minimal project for the package's tests."""

SECRET_KEY = "tests-only"
DEBUG = True
INSTALLED_APPS = ["django.contrib.staticfiles", "bellbird_theme"]
STATIC_URL = "static/"
USE_TZ = True
