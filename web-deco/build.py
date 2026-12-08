#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the foreground silhouette layer (winter night: city skyline / stag /
snowman / snow field) and inject it into ../index.html between DECO markers.

Run `python web-deco/build.py` from the repo root (or from anywhere: paths are
resolved relative to this file). Previews land in web-deco/previews/.

Also writes fast deco-only previews (no WebGL needed) for shape iteration:
  shots/deco-preview-wide.html    (1600x900 stage, 16:9)
  shots/deco-preview-narrow.html  (480x1040 stage, portrait)
  shots/deco-preview-figures.html (stag + snowman large, for anatomy tweaks)

Edit geometry below, run `python build.py`, then screenshot to review.
"""
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parent
HTML = ROOT.parent / "index.html"
SHOTS = ROOT / "previews"

SIL = "#07040b"        # figure silhouette: near black
CITY = "#0d0714"       # skyline body
SNOW = "#0e0813"       # foreground snow fill

CSS = """
  .deco{position:fixed;inset:0;width:100%;height:100%;z-index:2;pointer-events:none;display:block}
  #deco-narrow{display:none}
  @media (max-aspect-ratio:1/1){ #deco-wide{display:none} #deco-narrow{display:block} }
  .script{z-index:3}.hint{z-index:3}.status{z-index:3}.sparkle{z-index:3}.bar{z-index:4}
  @media (max-width:680px) and (orientation:portrait){
    .hint{top:calc(env(safe-area-inset-top,0px) + 96px);bottom:auto;left:0;right:0;transform:none;
      font-size:10px;opacity:.7;animation:hintOut 1.6s ease 7s forwards;}
  }
  @keyframes hintOut{to{opacity:0;visibility:hidden}}
"""


# --------------------------------------------------------------------------- #
# silhouette geometry: local coords, feet on y=0, up is negative
# --------------------------------------------------------------------------- #
DEER = """
<g id="{p}deer-shape">
 <path d="M -80 -112 C -94 -120 -96 -134 -84 -138 L 4 -140 C 28 -140 46 -132 52 -118 C 56 -106 48 -96 36 -92 L -32 -86 C -58 -84 -76 -94 -80 -112 Z"/>
 <path d="M -82 -128 C -92 -132 -100 -124 -92 -116 C -88 -120 -84 -122 -78 -122 Z"/>
 <path d="M 30 -134 C 42 -150 54 -164 63 -176 L 82 -167 C 71 -154 56 -134 47 -117 Z"/>
 <path d="M 64 -182 C 66 -192 76 -196 86 -194 L 104 -186 C 108 -182 106 -176 100 -174 L 82 -169 C 70 -167 64 -174 64 -182 Z"/>
 <path d="M 66 -190 L 55 -206 L 74 -197 Z"/>
 <path d="M 78 -196 L 82 -214 L 92 -197 Z"/>
 <path d="M 24 -94 L 38 -94 L 42 -48 L 44 0 L 36 0 L 34 -48 Z"/>
 <path d="M 38 -94 L 50 -94 L 54 -50 L 56 0 L 48 0 L 46 -50 Z"/>
 <path d="M -56 -92 L -44 -92 L -40 -46 L -38 0 L -46 0 L -48 -46 Z"/>
 <path d="M -72 -94 L -60 -94 L -56 -48 L -54 0 L -62 0 L -64 -48 Z"/>
 <g fill="none" stroke-width="3" stroke-linecap="round">
  <path d="M 72 -186 C 66 -208 57 -228 46 -242"/>
  <path d="M 68 -196 L 88 -206"/>
  <path d="M 60 -216 C 48 -222 36 -224 28 -224"/>
  <path d="M 52 -232 C 42 -238 32 -240 24 -242"/>
  <path d="M 76 -188 C 82 -212 84 -230 82 -246"/>
  <path d="M 81 -218 L 96 -228"/>
  <path d="M 83 -236 L 94 -244"/>
 </g>
</g>
"""

SNOWMAN = """
<g id="{p}snowman-shape">
 <circle cx="0" cy="-29" r="29"/>
 <circle cx="0" cy="-70" r="20"/>
 <circle cx="3" cy="-100" r="16"/>
 <path d="M -18 -90 L 30 -88 L 30 -80 L -17 -78 Z"/>
 <rect x="-27" y="-117" width="54" height="6" rx="3"/>
 <path d="M -12 -117 L -13.5 -139 L 13.5 -139 L 12 -117 Z"/>
 <path d="M 19 -98 L 38 -94 L 19 -90 Z"/>
 <g fill="none" stroke-width="3.6" stroke-linecap="round">
  <path d="M -19 -70 L -44 -84"/>
  <path d="M -36 -78 L -44 -92"/>
  <path d="M 19 -70 L 44 -80"/>
  <path d="M 36 -75 L 44 -88"/>
 </g>
</g>
"""


def skyline_path(width, bottom, tops):
    d = f"M 0 {bottom} L 0 {tops[0][2]}"
    for x0, x1, t in tops:
        d += f" L {x0} {t} L {x1} {t}"
    d += f" L {width} {bottom} Z"
    return d


def bank_top(top_pts):
    d = f"M {top_pts[0][0]} {top_pts[0][1]}"
    for i in range(1, len(top_pts)):
        x0, y0 = top_pts[i - 1]
        x1, y1 = top_pts[i]
        cx = (x0 + x1) / 2
        d += f" Q {cx} {(y0 + y1) / 2 - 4} {x1} {y1}"
    return d


def bank_path(top_pts, width, bottom):
    return bank_top(top_pts) + f" L {width} {bottom} L 0 {bottom} Z"


def windows(tops, bottom, seed=7, skip=0.42):
    rnd = random.Random(seed)
    out = []
    for x0, x1, t in tops:
        w = x1 - x0
        if w < 24 or t > bottom - 90:
            continue
        cols = max(1, min(4, int(w // 14)))
        rows = min(3, max(1, int((bottom - t - 26) // 24)))
        for r in range(rows):
            for c in range(cols):
                if rnd.random() < skip:
                    continue
                x = x0 + 6 + c * 14 + rnd.uniform(-1.2, 1.2)
                y = t + 10 + r * 22
                col = "#ffd39a" if rnd.random() < 0.66 else "#ffc2e6"
                op = rnd.uniform(0.30, 0.85)
                out.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="2.8" height="4" rx="1" '
                    f'fill="{col}" opacity="{op:.2f}"/>'
                )
    return "\n".join(out)


def flakes(count, x0, x1, y0, y1, seed):
    rnd = random.Random(seed)
    out = []
    for _ in range(count):
        x = rnd.uniform(x0, x1)
        y = y1 - (y1 - y0) * (rnd.random() ** 1.5)
        r = rnd.uniform(0.8, 2.6)
        col = "#fff3dd" if rnd.random() < 0.5 else "#ffd7ef"
        op = rnd.uniform(0.07, 0.34)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{col}" opacity="{op:.2f}"/>')
    return "\n".join(out)


def figure(p, name, x, feet, s, rim_shift="-2.6,-2.6"):
    dx, dy = rim_shift.split(",")
    return f"""
<g transform="translate({x} {feet}) scale({s})">
 <use href="#{p}{name}-shape" xlink:href="#{p}{name}-shape" fill="url(#{p}warm)" stroke="url(#{p}warm)" stroke-width="1" filter="url(#{p}soft2)" opacity=".30" transform="translate(-6 -4) scale(1.03)"/>
 <use href="#{p}{name}-shape" xlink:href="#{p}{name}-shape" fill="url(#{p}warm)" stroke="url(#{p}warm)" stroke-width="2.2" filter="url(#{p}soft)" opacity=".85" transform="translate({dx} {dy})"/>
 <use href="#{p}{name}-shape" xlink:href="#{p}{name}-shape" fill="{SIL}" stroke="{SIL}" stroke-width="1.6"/>
</g>"""


def defs_block(p):
    return f"""<defs>
<linearGradient id="{p}warm" x1="0" y1="1" x2="1" y2="0">
 <stop offset="0" stop-color="#ffd39b"/><stop offset=".55" stop-color="#ffb2dc"/><stop offset="1" stop-color="#ff9ecd"/>
</linearGradient>
<radialGradient id="{p}glow" cx="50%" cy="100%" r="60%">
 <stop offset="0" stop-color="#ffc07a" stop-opacity=".34"/>
 <stop offset=".45" stop-color="#ee86bb" stop-opacity=".12"/>
 <stop offset="1" stop-color="#000000" stop-opacity="0"/>
</radialGradient>
<linearGradient id="{p}haze" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#ffb27a" stop-opacity="0"/>
 <stop offset="1" stop-color="#ffb27a" stop-opacity=".16"/>
</linearGradient>
<linearGradient id="{p}ridge" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a1726"/><stop offset=".45" stop-color="#0a0610"/><stop offset="1" stop-color="#010102"/>
</linearGradient>
<filter id="{p}soft" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.6"/></filter>
<filter id="{p}soft2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="8"/></filter>
{DEER.format(p=p)}
{SNOWMAN.format(p=p)}
</defs>"""


def scene(p, cls, W, H, tops, back, front, deer, snowman, flake_args, antennas):
    d = [f'<svg class="{cls}" id="{p}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" '
         'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
         'aria-hidden="true" focusable="false">',
         defs_block(p)]

    # 1. sky haze above the horizon so silhouettes always have a lit backdrop
    d.append(f'<rect x="0" y="{H*0.62:.0f}" width="{W}" height="{H*0.38:.0f}" fill="url(#{p}haze)"/>')
    # 2. city light pollution
    d.append(f'<ellipse cx="{W/2:.0f}" cy="{H*0.885:.0f}" rx="{W*0.60:.0f}" ry="{H*0.145:.0f}" fill="url(#{p}glow)"/>')
    # 3. skyline
    d.append(f'<path d="{skyline_path(W, H, tops)}" fill="{CITY}"/>')
    d.append(f'<path d="{skyline_path(W, H, tops)}" fill="none" stroke="url(#{p}warm)" stroke-width="1.6" opacity=".30" filter="url(#{p}soft)"/>')
    d.append(f'<g>{windows(tops, H)}</g>')
    d.append(f'<g stroke="{CITY}" stroke-width="1.8" opacity=".9">{antennas}</g>')
    # 4. back bank, lit ridge
    d.append(f'<path d="{bank_path(back, W, H)}" fill="{SNOW}" opacity=".97"/>')
    d.append(f'<path d="{bank_top(back)}" fill="none" stroke="url(#{p}warm)" stroke-width="6" opacity=".16" filter="url(#{p}soft2)"/>')
    d.append(f'<path d="{bank_top(back)}" fill="none" stroke="url(#{p}warm)" stroke-width="1.4" opacity=".22" filter="url(#{p}soft)"/>')
    # 5. figures
    d.append(figure(p, "deer", deer[0], deer[1], deer[2]))
    d.append(figure(p, "snowman", snowman[0], snowman[1], snowman[2]))
    # 6. front bank
    d.append(f'<path d="{bank_path(front, W, H)}" fill="url(#{p}ridge)"/>')
    d.append(f'<path d="{bank_top(front)}" fill="none" stroke="url(#{p}warm)" stroke-width="5" opacity=".05" filter="url(#{p}soft2)"/>')
    # 7. snow falling in front
    d.append(f'<g style="mix-blend-mode:screen">{flakes(*flake_args)}</g>')
    d.append("</svg>")
    return "\n".join(d)


# --------------------------------------------------------------------------- #
# wide stage (desktop / landscape): 1600x900
# --------------------------------------------------------------------------- #
WIDE_TOPS = [
    (0, 34, 806), (34, 70, 742), (70, 104, 800), (104, 168, 782), (168, 220, 796),
    (220, 276, 776), (276, 348, 790), (348, 414, 768), (414, 468, 800), (468, 540, 780),
    (540, 622, 794), (622, 664, 770), (664, 740, 792), (740, 810, 778), (810, 878, 796),
    (878, 940, 780), (940, 1002, 794), (1002, 1066, 770), (1066, 1136, 792), (1136, 1198, 774),
    (1198, 1258, 794), (1258, 1320, 778), (1320, 1384, 796), (1384, 1442, 772), (1442, 1482, 796),
    (1482, 1516, 738), (1516, 1560, 740), (1560, 1600, 802),
]
WIDE_BACK = [(0, 830), (130, 820), (260, 836), (390, 826), (520, 822), (650, 838),
             (780, 830), (900, 824), (1030, 834), (1160, 826), (1290, 834), (1420, 824), (1600, 822)]
WIDE_FRONT = [(0, 862), (150, 854), (300, 866), (450, 862), (600, 858), (750, 870),
              (900, 866), (1050, 860), (1200, 868), (1350, 872), (1500, 866), (1600, 870)]

WIDE = scene(
    "deco-wide", "deco", 1600, 900, WIDE_TOPS, WIDE_BACK, WIDE_FRONT,
    deer=(246, 880, 0.68), snowman=(1296, 884, 1.02),
    flake_args=(58, 0, 1600, 690, 900, 11),
    antennas='<line x1="52" y1="742" x2="52" y2="712"/><line x1="1499" y1="738" x2="1499" y2="708"/>',
)

# --------------------------------------------------------------------------- #
# narrow stage (portrait phone): 480x1040
# --------------------------------------------------------------------------- #
NARROW_TOPS = [
    (0, 20, 928), (20, 52, 890), (52, 82, 924), (82, 118, 904), (118, 152, 928),
    (152, 192, 908), (192, 230, 926), (230, 268, 900), (268, 310, 924), (310, 348, 906),
    (348, 388, 926), (388, 424, 902), (424, 452, 926), (452, 468, 884), (468, 480, 930),
]
NARROW_BACK = [(0, 946), (80, 938), (160, 950), (240, 944), (320, 938), (400, 950), (480, 944)]
NARROW_FRONT = [(0, 984), (90, 978), (180, 988), (270, 984), (360, 980), (450, 988), (480, 982)]

NARROW = scene(
    "deco-narrow", "deco", 480, 1040, NARROW_TOPS, NARROW_BACK, NARROW_FRONT,
    deer=(112, 946, 0.50), snowman=(428, 942, 0.78),
    flake_args=(44, 0, 480, 820, 1040, 12),
    antennas='<line x1="36" y1="890" x2="36" y2="866"/><line x1="458" y1="884" x2="458" y2="860"/>',
)

DECO = f"""<!-- __DECO_HTML_START__ -->
{WIDE}
{NARROW}
<!-- __DECO_HTML_END__ -->"""


# --------------------------------------------------------------------------- #
# quick previews (no WebGL, ~1s to render)
# --------------------------------------------------------------------------- #
PREVIEW_BG = """
html,body{margin:0;height:100%;overflow:hidden;background:#000;}
body{background-image:
  radial-gradient(ellipse 46% 30% at 50% 62%, rgba(255,214,190,.15), rgba(0,0,0,0) 70%),
  radial-gradient(ellipse 34% 22% at 50% 74%, rgba(255,196,150,.12), rgba(0,0,0,0) 70%),
  radial-gradient(ellipse 72% 26% at 50% 90%, rgba(255,178,122,.10), rgba(0,0,0,0) 72%);}
svg{display:block;}
"""


def preview_wide():
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + PREVIEW_BG +
            "svg{position:fixed;inset:0;width:100%;height:100%}</style></head><body>" + WIDE + "</body></html>")


def preview_narrow():
    return ("<!doctype html><html><head><meta charset='utf-8'><style>" + PREVIEW_BG +
            "html,body{width:390px;height:844px;}svg{position:absolute;left:0;top:0;width:390px;height:844px}"
            "</style></head><body>" + NARROW + "</body></html>")


def preview_figures():
    p = "pv"
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>
html,body{{margin:0;height:100%;background:#050208;overflow:hidden}}
body{{background-image:radial-gradient(ellipse 50% 40% at 50% 70%, rgba(255,200,160,.18), rgba(0,0,0,0) 70%)}}
svg{{position:absolute;inset:0;width:100%;height:100%}}
</style></head><body>
<svg viewBox="0 0 1200 560" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
{defs_block(p)}
<g transform="translate(330 520) scale(1.8)">{DEER.format(p=p)}</g>
<g transform="translate(900 520) scale(2.6)">{SNOWMAN.format(p=p)}</g>
<line x1="0" y1="520" x2="1200" y2="520" stroke="#3a2c44" stroke-width="1.5"/>
</svg></body></html>"""


def main():
    text = HTML.read_text(encoding="utf-8")
    text = re.sub(
        r"/\* __DECO_CSS_START__ \*/.*?/\* __DECO_CSS_END__ \*/",
        lambda m: "/* __DECO_CSS_START__ */" + CSS + "  /* __DECO_CSS_END__ */",
        text,
        flags=re.S,
    )
    text = re.sub(
        r"<!-- __DECO_HTML_START__ -->.*?<!-- __DECO_HTML_END__ -->",
        lambda m: DECO,
        text,
        flags=re.S,
    )
    HTML.write_text(text, encoding="utf-8")

    SHOTS.mkdir(exist_ok=True)
    (SHOTS / "deco-preview-wide.html").write_text(preview_wide(), encoding="utf-8")
    (SHOTS / "deco-preview-narrow.html").write_text(preview_narrow(), encoding="utf-8")
    (SHOTS / "deco-preview-figures.html").write_text(preview_figures(), encoding="utf-8")
    print(f"injected deco layer into {HTML}")
    print("previews: shots/deco-preview-wide.html | -narrow.html | -figures.html")


if __name__ == "__main__":
    main()
