# django-bellbird-theme

The shared look of Bellbird's Django apps (HR Guru, Equip Guru, Media Guru),
as a Django app that ships static files only. Today: textured page
backgrounds for Pico.

## What it ships

`bellbird/backgrounds.css` adds textured themes. A page stays plain until the
app sets `<html data-texture>`:

| `data-texture` | Texture | Pair with |
| --- | --- | --- |
| `croissant` | croissant crumb (`img/croissant-crumb.webp`) | `data-theme="light"` |
| `chocolate` | marbled chocolate paint (`img/chocolate.webp`) | `data-theme="dark"` |

Each texture sits under an 80% veil of Pico's background colour. Printed
pages are plain. `<span class="bellbird-swatch" data-texture-swatch="chocolate">`
draws a small round sample of a texture, for a theme menu. The images come
from the Bellbird Bakery Design System's textures, resized to 1920px WebP.

## Using it

Install the wheel from a release, as the apps do with `django-pocketid`:

```toml
# pyproject.toml
dependencies = ["django-bellbird-theme"]

[tool.uv.sources]
django-bellbird-theme = { url = "https://github.com/bellbird-bakery/django-bellbird-theme/releases/download/v0.2.0/django_bellbird_theme-0.2.0-py3-none-any.whl" }
```

Then add the app and load the stylesheet after Pico:

```python
INSTALLED_APPS = [..., "bellbird_theme"]
```

```django
<link rel="stylesheet" href="{% static 'vendor/pico.min.css' %}">
<link rel="stylesheet" href="{% static 'bellbird/backgrounds.css' %}">
```

Then set `data-texture` (and the matching `data-theme`) from the app's
theme menu. HR Guru's `static/theme.js` keeps the choice in `localStorage`.
Leave the stylesheet off pages that should never be textured. To change the strength in one app, set `--bg-veil` on
`:root` in a stylesheet loaded after this one.

## What may go in this repo

This repo is public. Only put things here that are already public:

- Stylesheets and front-end assets for the apps' look.
- Brand images resized for the web, of a kind the bakery already shows publicly.

Never put these here:

- Anything about staff, customers, pay or suppliers.
- Hostnames, internal addresses, credentials or tokens.
- App code or business rules.
- Original or full-resolution design-system files.

If in doubt, leave it in the app.

## Releasing

1. Bump `version` in `pyproject.toml` and add a `CHANGELOG.md` entry.
2. Tag `v<version>` and push the tag. The Release workflow checks that the
   tag matches, then builds the release.
3. Bump the tag in each app when you're ready for it there.
