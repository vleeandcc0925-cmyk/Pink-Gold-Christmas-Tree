<img width="1392" height="920" alt="image" src="https://github.com/user-attachments/assets/06b7a95e-2604-42eb-8749-01574b451a09" /># Pink & Gold Galaxy Christmas Tree

An interactive 3D Christmas tree built with Python, ModernGL, Pygame, and NumPy.

A sparkling Christmas scene featuring golden stars, pink and gold particles, swirling galaxy rings, and animated snowfall.

![img.png](img.png)

## Features

- Interactive 3D particle Christmas tree
- Glowing golden star and pink-white light ribbons
- Animated snowfall and sparkling galaxy background
- Pink and gold particle rings
- Camera rotation and zoom
- Screenshot capture

## Requirements

- Python 3.10+
- NumPy
- Pygame
- ModernGL
- An OpenGL 3.3+ compatible environment

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python purple_christmas_tree_fixed_layout.py
```

For lower graphics quality:

```bash
python purple_christmas_tree_fixed_layout.py --quality low
```

## Controls

| Key | Action |
|---|---|
| Mouse drag | Rotate camera |
| Mouse wheel | Zoom |
| Space | Toggle auto-rotation |
| R | Reset camera |
| S | Save screenshot |
| Esc | Exit |

## About

A personal Christmas animation project inspired by glowing particle art and festive galaxy aesthetics.

Merry Christmas!

---

## Web version (single-file page)

`index.html` is a dependency-free WebGL page (particles + bloom, with a Canvas-2D
fallback). Open it in any browser, or use the GitHub Pages build:

<https://vleeandcc0925-cmyk.github.io/Pink-Gold-Christmas-Tree/>

### What this fork changes

- Phones now run the real WebGL scene instead of the Canvas-2D fallback. Portrait
  and landscape phones get separate camera framing; tablets default to the
  standard quality preset, phones to the light one.
- A foreground silhouette layer sits between the WebGL canvas and the UI: city
  skyline with warm windows, two snow banks, a stag and a snowman. Two
  compositions (`#deco-wide` at 1600x900 and `#deco-narrow` at 480x1040) swap
  automatically by window aspect ratio. Silhouettes are near-black with a
  pink/gold rim light and a soft glow.
- "保存图片 / Save picture" composites the WebGL frame, the silhouette layer and
  the calligraphy title into one PNG without the toolbar.
- Portrait phones center the title along the top, the hint fades out after a few
  seconds, and auto quality fallback drops to the light preset once if a phone
  cannot hold ~20 fps.

### Editing this layer

Silhouettes, skyline buildings, snow banks and the layer placement are generated
by `web-deco/build.py`:

```bash
python web-deco/build.py
```

It rewrites only the two marked blocks in `index.html`
(`/* __DECO_CSS_START__ */` and `<!-- __DECO_HTML_START__ -->`) and writes fast
deco-only previews to `web-deco/previews/` (no WebGL needed for shape tweaks).

Other knobs:

- Title text: search `Merry Christmas` in `index.html` — one in the DOM, one in
  the export canvas code.
- Palette: `palette` and `buildParticles()` in `index.html` for the particles;
  `SIL` / `CITY` / `SNOW` constants in `web-deco/build.py` for the layer.
- Camera: `defaultDistance()`, `targetZ` inside `matrix()`, and
  `HEIGHT` / `TURNS` / `BASE_R` near the top of the script.
