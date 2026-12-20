import re
from pathlib import Path

from django.contrib.staticfiles import finders
from django.core.management import call_command
from django.test import override_settings

CSS = "bellbird/backgrounds.css"


def test_the_app_ships_its_stylesheet_and_both_images():
    for path in (CSS, "bellbird/img/croissant-crumb.webp", "bellbird/img/chocolate.webp"):
        assert finders.find(path), path


def test_every_image_the_stylesheet_names_exists():
    css = Path(finders.find(CSS))
    for url in re.findall(r'url\("([^"]+)"\)', css.read_text()):
        assert (css.parent / url).is_file(), url


def test_manifest_storage_rewrites_the_image_urls(tmp_path):
    storages = {
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"}
    }
    with override_settings(STATIC_ROOT=tmp_path, STORAGES=storages):
        call_command("collectstatic", interactive=False, verbosity=0)
    built = next(tmp_path.glob("bellbird/backgrounds.*.css")).read_text()
    assert re.search(r'url\("img/croissant-crumb\.[0-9a-f]{12}\.webp"\)', built)
    assert re.search(r'url\("img/chocolate\.[0-9a-f]{12}\.webp"\)', built)


def test_a_page_is_plain_until_it_names_a_texture():
    css = Path(finders.find(CSS)).read_text()
    rules = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for selector in re.findall(r"([^{}]+)\{[^{}]*background-image:[^{}]*url", rules):
        assert "data-texture" in selector, selector.strip()
