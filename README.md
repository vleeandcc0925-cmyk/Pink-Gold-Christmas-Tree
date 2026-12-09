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

### The zoom reveal

The camera distance is the reveal control:

- Two-finger pinch-in (phones) or scrolling out / wheel-down (desktop) pulls the
  camera back. Past the normal framing the tree's own particles lift off, drift
  through the tree volume and gather into the name 刘佳丽.
- The name is a real 3D object in the scene, not a cover title: an extruded letter
  slab built from the tree's particles (fixed world basis, per-particle depth slot,
  front faces brighter). The slab is tilted a little and sways slowly, so you can see
  its thickness from the front — and when you drag the scene, the letters turn with it.
- A slim zoom slider sits in the bottom-right corner for people who prefer dragging
  (and for screen recording). It drives the same camera distance as the gesture.
  It stays small and fades until touched, so the scene keeps the stage.
- Pull back in (pinch-out / slider left) and the name dissolves while the tree reforms.
- The ribbon and the star fade out while the name exists; the rest of the tree stays
  faintly visible behind the letters.
- 保存图片 / Save picture exports the current frame plus the calligraphy title, never
  the UI.

### Knobs

- Name: `const NAME='刘佳丽'` next to the `pinch-to-name morph` comment (2-4 CJK
  characters read best).
- Reveal timing: `applyZoom()` maps camera distance onto `morphTarget` with
  `smooth((zoomProgress()-.66)/.34)`, and the slider range is `Z_MIN=13` / `Z_MAX=29`.
- 3D thickness / tilt: `u_text_depth` (1.85) in the particle uniform block and the
  `nameSk` slab tilt (`0.18 + 0.07*sin`) just above it.
- Title text: search `Merry Christmas` in `index.html` — one in the DOM, one in the
  export canvas code.
- Palette: `palette` and `buildParticles()` in `index.html`.
- Camera: `defaultDistance()`, `targetZ` inside `matrix()`, and `HEIGHT` / `TURNS` /
  `BASE_R` near the top of the script.
