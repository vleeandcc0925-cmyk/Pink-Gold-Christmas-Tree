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
- "保存图片 / Save picture" exports the WebGL frame plus the calligraphy title into
  one PNG without the toolbar. Portrait phones keep the title centered in the
  exported image, matching the page.
- Portrait phones center the title along the top, the hint fades out after a few
  seconds, and auto quality fallback drops to the light preset once if a phone
  cannot hold ~20 fps.

### The reveal slider

A slim slider sits at the bottom of the page and can be dragged back and forth:

- Left end: the tree as usual. Pull it right and the tree's own particles lift
  off in arcs, drift through the tree's volume and sparkle into the name "刘佳丽"
  — the name sits *inside* the scene (it is built from the tree points in
  world space, with real depth, not pasted as a flat cover title). The ribbon
  and the star fade out, while the rest of the tree stays faintly visible
  behind the letters. Pull it back and the tree reforms.
- The letters are deliberately sparse: only a fraction of the particles join the
  name (outline sampling plus occasional interior points), so the name reads as
  dust the tree gives up rather than as a solid lit slab.
- Save a picture with the slider at the right end to get a shareable
  name-in-the-tree poster (the exported PNG never contains the UI).
- Keyboard: arrow keys nudge the slider, `R` resets it, `S` saves a picture.

### Knobs

- Name: `const NAME='刘佳丽'` next to the `pinch-to-name morph` comment (2-4 CJK
  characters read best).
- Reveal timing: `setBar()` maps slider travel onto `morphTarget`; the
  `smooth((barT-.34)/.66)` curve keeps the tree untouched for the first third
  of the travel.
- Title text: search `Merry Christmas` in `index.html` — one in the DOM, one in
  the export canvas code.
- Palette: `palette` and `buildParticles()` in `index.html`.
- Camera: `defaultDistance()`, `targetZ` inside `matrix()`, and
  `HEIGHT` / `TURNS` / `BASE_R` near the top of the script.
