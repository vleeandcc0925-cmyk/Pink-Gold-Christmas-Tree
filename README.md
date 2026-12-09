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
  front faces brighter). It stays upright — no skew — and turns with the scene when you
  drag the view.
- The letters use **Smiley Sans / 得意黑** (an open-source display typeface by
  atelier-anchor, SIL OFL). Only the three glyphs are embedded, as a ~3 KB base64
  subset, so the page stays a single dependency-free file.
- While the name is out, two extra particle effects wake up:
  - **(C) fireflies** — a field of slow drifting, breathing motes with depth-of-field
    bokeh, scattered through the whole scene all the time.
  - **(D) ornaments** — small particle-built decorations (a five-point star, a gift
    box, a bell) orbit the letters on a tilted 3D ring, each shape made of a few
    thousand points and fading in with the name.
- A slim zoom slider sits in the bottom-right corner for people who prefer dragging
  (and for screen recording). It drives the same camera distance as the gesture.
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
- 3D thickness: `u_text_depth` (1.4) in the particle uniform block; the slab is
  upright, no skew.
- Effects: firefly group (`n(13000)`, kind 16) and ornament group
  (`starPoints`/`giftPoints`/`bellPoints`, kind 17) at the end of `buildParticles()`;
  their glow profiles live in `PARTICLE_FS` (`v_kind == 16` / `17`).
- Name font: the `@font-face` for `SmileySans` at the top of `<style>` (base64 subset
  of Smiley Sans; swap the data URL to change it).
- Title text: search `Merry Christmas` in `index.html` — one in the DOM, one in the
  export canvas code.
- Palette: `palette` and `buildParticles()` in `index.html`.
- Camera: `defaultDistance()`, `targetZ` inside `matrix()`, and `HEIGHT` / `TURNS` /
  `BASE_R` near the top of the script.

### v6 - hand-lettered name and a scene that answers you

- The name is now drawn from the hand-lettered mark supplied for this page
  (`NAME_MARK`, an embedded alpha PNG) instead of a font silhouette, so the
  letters keep the brush strokes. The old font path stays as the fallback while
  the image decodes.
- The effects are part of the set rather than a layer on top:
  - **pointer gust** - dragging or moving the cursor stirs the snow, floor dust
    and fireflies into a slow whirlpool under the pointer, with a stardust aura
    and ripple in the composite pass;
  - **reveal shockwave** - when the zoom passes the reveal threshold one ring of
    energy rolls across the floor, lifting snow and flaring the tree;
  - **breathing set** - a very slow global breath makes the whole scene expand
    and contract, and the fireflies pulse with it;
  - **stardust flight** - while the particles travel from the tree into the
    letters they burn brighter and longer, so the tree visibly streams into the
    name;
  - **ornaments react** - the star, gift and bell keep orbiting, leaning with the
    pointer gust.
- `shots/cdp-scene.mjs`, `cdp-pointer.mjs` and `cdp-frames.mjs` are the QA
  harnesses used to capture the stills and the demo GIFs.
