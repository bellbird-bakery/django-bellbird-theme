# django-bellbird-theme

The shared look of Bellbird's Django apps (HR Guru, Equip Guru, Media Guru),
as a Django app that ships static files only. Today: textured page
backgrounds for Pico.

## What it ships

- `bellbird/backgrounds.css` puts a texture behind every page, under an 80%
  veil of Pico's background colour. It follows `<html data-theme>` and falls
  back to the system setting. Printed pages are plain.
- `bellbird/img/bg-light.webp` is croissant crumb, and
  `bellbird/img/bg-dark.webp` is butter churned. Both come from the Bellbird
  Bakery Design System's textures, resized to 1920px WebP.

## Using it

The repo is private, so installing it needs GitHub access. Install it from a
tag:

```toml
# pyproject.toml
dependencies = ["django-bellbird-theme"]

[tool.uv.sources]
django-bellbird-theme = { git = "https://github.com/bellbird-bakery/django-bellbird-theme", tag = "v0.1.0" }
```

Locally, `gh auth setup-git` gives git (and so uv) your GitHub login. A
Docker build or CI needs a token with read access to this repo, passed as a
build secret, never baked into an image layer.

Then add the app and load the stylesheet after Pico:

```python
INSTALLED_APPS = [..., "bellbird_theme"]
```

```django
<link rel="stylesheet" href="{% static 'vendor/pico.min.css' %}">
<link rel="stylesheet" href="{% static 'bellbird/backgrounds.css' %}">
```

Leave it off pages that should stay plain, such as public forms or documents
meant for printing. To change the strength in one app, set `--bg-veil` on
`:root` in a stylesheet loaded after this one.

## Releasing

1. Bump `version` in `pyproject.toml` and add a `CHANGELOG.md` entry.
2. Tag `v<version>` and push the tag. The Release workflow checks that the
   tag matches, then builds the release.
3. Bump the tag in each app when you're ready for it there.
