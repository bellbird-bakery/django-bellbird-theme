# Changelog

## 0.2.0

- Textures are opt-in themes: a page is plain until `<html data-texture>` names one (`croissant` or `chocolate`). 0.1.0 showed a texture on every page by light or dark mode; an app upgrading needs a theme menu, or its own script, to set the attribute.
- Images named for their texture: `img/croissant-crumb.webp`, and the dark texture is now the marbled chocolate paint (`img/chocolate.webp`) in place of butter churned.
- `.bellbird-swatch` with `data-texture-swatch` draws a small round sample for menu buttons.

## 0.1.0

- Textured page backgrounds for Pico: `bellbird/backgrounds.css` with croissant crumb (light) and butter churned (dark) from the Bellbird Bakery Design System, under an 80% veil.
