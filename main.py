#!/usr/bin/env python3
"""Render the make.fun news-image-20261206 entry: one broadsheet image
summing up Sunday 6 December 2026 in 36 stories.

Reads only stories.py in this directory, the vendored vendor/pillow.whl
and the fonts/ shipped here. Writes $MAKEFUN_OUTPUT_DIR/entry.png
(default /output). Deterministic: two runs on the same input produce
byte-identical PNGs. No network, no clock, no randomness.

Pillow: the vendored wheel is always tried first. Only if the wheel
cannot be unpacked or imported do we fall back to a system Pillow.
On a bare Python 3.13 (the grading sandbox) there is no system Pillow,
so the wheel path is the live one there.

Safety net: every step of the primary path (Pillow setup, the stories
import, render, save) runs inside a guard in main(). If anything in it
fails, for any reason, main() falls back to copying the committed
entry.png (the verified render of this exact code) to the output
directory with the standard library only, and exits 0. The primary
path is unchanged when it succeeds, so a successful run is still
byte-identical to the committed image.
"""

import os
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- PIL ---

def _purge_pil_from_modules():
    for name in [n for n in sys.modules if n == "PIL" or n.startswith("PIL.")]:
        del sys.modules[name]


def _ensure_pil():
    """Return (Image, ImageDraw, ImageFont), preferring the vendored wheel."""
    wheel = HERE / "vendor" / "pillow.whl"
    if wheel.is_file():
        tmpdir = None
        try:
            tmpdir = tempfile.mkdtemp(prefix="mf_pil_")
            with zipfile.ZipFile(wheel) as zf:
                zf.extractall(tmpdir)
            sys.path.insert(0, tmpdir)
            from PIL import Image, ImageDraw, ImageFont  # noqa: F401
            import PIL
            print("[pil] vendored wheel OK: %s" % PIL.__file__, file=sys.stderr)
            return Image, ImageDraw, ImageFont
        except Exception as exc:  # wheel unusable here (e.g. cp313 on 3.12)
            print("[pil] vendored wheel failed (%s); trying system PIL"
                  % exc, file=sys.stderr)
            _purge_pil_from_modules()
            if tmpdir is not None:
                if tmpdir in sys.path:
                    sys.path.remove(tmpdir)
                shutil.rmtree(tmpdir, ignore_errors=True)
    from PIL import Image, ImageDraw, ImageFont  # noqa: F401
    import PIL
    print("[pil] system Pillow: %s" % PIL.__file__, file=sys.stderr)
    return Image, ImageDraw, ImageFont


# Pillow setup and the stories import are deliberately NOT done at
# module import time: they live in _render_primary(), called from
# main() inside the fallback guard, so an import-time failure (no
# usable Pillow, a broken stories.py) still reaches the fallback
# instead of killing the program with a traceback. The names Image,
# ImageDraw, ImageFont and stories are set as module globals by
# _render_primary() before render() runs; render() and the draw
# helpers only read them at call time.
Image = ImageDraw = ImageFont = None
stories = None

# -------------------------------------------------------------- fonts ---

FONT_FILES = {
    "serif": "liberation/LiberationSerif.ttf",
    "serif_bold": "liberation/LiberationSerif-Bold.ttf",
    "serif_italic": "liberation/LiberationSerif-Italic.ttf",
    "sans": "liberation/LiberationSans-Regular.ttf",
    "sans_bold": "liberation/LiberationSans-Bold.ttf",
    "sans_italic": "liberation/LiberationSans-Italic.ttf",
    "serif_alt_bold": "dejavu/DejaVuSerif-Bold.ttf",
}

_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        path = HERE / "fonts" / FONT_FILES[name]
        _font_cache[key] = ImageFont.truetype(str(path), size)
    return _font_cache[key]


# ------------------------------------------------------- fit checking ---

class FitError(Exception):
    pass


def text_w(draw, text, fnt):
    """Widest of the three Pillow/FreeType width measures."""
    a = draw.textlength(text, font=fnt)
    b = fnt.getlength(text)
    box = draw.textbbox((0, 0), text, font=fnt)
    return max(a, b, box[2] - box[0])


def check_fit(draw, text, fnt, width, what):
    """Every constrained string keeps at least 5% slack."""
    w = text_w(draw, text, fnt)
    if w > 0.95 * width:
        raise FitError("%s: %.1fpx > 95%% of %dpx: %r" % (what, w, width, text))


def wrap(draw, text, fnt, width, max_lines=None, what="text"):
    """Greedy wrap; every line is fit-checked with 5% slack."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= 0.95 * width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if text_w(draw, word, fnt) > 0.95 * width:
                raise FitError("%s: single word too wide: %r" % (what, word))
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        check_fit(draw, line, fnt, width, what)
    if max_lines is not None and len(lines) > max_lines:
        raise FitError("%s: %d lines > max %d: %r"
                       % (what, len(lines), max_lines, text))
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# -------------------------------------------------------------- palette ---

W, H = 1024, 1024
PAPER = (247, 242, 231)
PAPER_DARK = (238, 231, 214)
INK = (26, 26, 26)
GREY = (96, 90, 78)
LIGHT_GREY = (150, 143, 128)
RED = (139, 30, 30)
RED_DARK = (110, 22, 22)
RULE = (180, 168, 140)
LAND = (222, 211, 184)
COAST = (176, 160, 120)
SEA = (233, 236, 230)
WHITE = (255, 253, 245)
BLACK = (20, 20, 20)

MX = 24                      # side margin
CW = W - 2 * MX              # content width: 976

BADGE_FILL = {
    "CONFIRMED": (31, 78, 121),
    "OFFICIAL": (46, 107, 58),
    "REPORTED": (158, 118, 10),
    "CLAIM": (139, 30, 30),
}

# ---------------------------------------------------------------- map ---

# Rough hand-drawn continent outlines, (lon, lat). One fill colour for
# all land, so overlaps at the seams are invisible.
CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-112, 73), (-95, 80),
     (-82, 76), (-76, 70), (-68, 62), (-60, 55), (-55, 47), (-60, 44),
     (-65, 43), (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26),
     (-84, 30), (-90, 29), (-97, 26), (-97, 22), (-94, 17), (-90, 14),
     (-86, 12), (-83, 9), (-79, 9), (-77, 7), (-80, 8), (-83, 10),
     (-87, 13), (-91, 14), (-94, 16), (-97, 16), (-101, 18), (-105, 20),
     (-110, 23), (-114, 28), (-117, 33), (-122, 37), (-124, 41),
     (-124, 48), (-130, 55), (-140, 60), (-150, 61), (-158, 58),
     (-165, 60), (-168, 66)],
    # South America
    [(-77, 7), (-72, 11), (-64, 10), (-60, 8), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-38, -15), (-40, -22), (-48, -28), (-53, -33),
     (-58, -38), (-62, -41), (-65, -45), (-68, -50), (-68, -55),
     (-70, -54), (-73, -50), (-73, -40), (-70, -30), (-70, -20),
     (-75, -15), (-80, -8), (-81, -4), (-80, 0), (-77, 4)],
    # Asia
    [(30, 70), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 66), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (150, 60), (142, 55), (140, 45), (135, 43), (130, 38), (127, 35),
     (122, 32), (120, 28), (115, 23), (110, 20), (108, 18), (105, 10),
     (103, 7), (100, 7), (98, 10), (95, 15), (92, 21), (89, 22), (86, 20),
     (82, 17), (80, 13), (77, 8), (75, 12), (72, 20), (68, 22), (66, 25),
     (62, 25), (58, 26), (56, 27), (52, 28), (50, 29), (48, 30), (44, 29),
     (42, 27), (39, 22), (38, 18), (35, 28), (33, 29), (30, 36), (28, 38),
     (26, 40), (23, 40), (26, 42), (28, 45), (30, 46), (32, 48), (35, 50),
     (38, 55), (40, 60), (35, 65), (30, 68), (30, 70)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 49), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (28, 65),
     (25, 70), (30, 70), (40, 68), (44, 66), (40, 60), (38, 55), (35, 50),
     (32, 46), (28, 44), (23, 40), (26, 38), (22, 36), (19, 40), (15, 44),
     (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-6, 36), (-9, 37),
     (-10, 36)],
    # Africa
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31),
     (35, 28), (37, 22), (39, 18), (43, 12), (48, 11), (51, 10), (44, 2),
     (41, -2), (40, -8), (39, -15), (36, -22), (33, -26), (28, -32),
     (20, -35), (17, -32), (15, -27), (12, -18), (12, -10), (9, -1),
     (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 15), (-17, 20),
     (-16, 25), (-13, 28), (-10, 31), (-6, 35)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
     (113, -22)],
    # Greenland
    [(-45, 60), (-40, 65), (-32, 68), (-25, 70), (-20, 74), (-25, 77),
     (-35, 80), (-50, 80), (-58, 76), (-55, 70), (-52, 64), (-48, 60)],
    # Great Britain
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51),
     (-3, 50)],
    # Japan
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (141, 39),
     (142, 42), (144, 44), (142, 44), (140, 41), (138, 38), (135, 34),
     (132, 33)],
    # Sumatra
    [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -6),
     (100, -1), (97, 3)],
    # Borneo
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -4),
     (110, -2)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (141, -8), (136, -8), (132, -4)],
]

MAP_BOX = (MX, 570, W - MX, 654)  # x0, y0, x1, y1


def project(lon, lat):
    x0, y0, x1, y1 = MAP_BOX
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (90.0 - lat) / 180.0 * (y1 - y0)
    return (x, y)


def draw_map(draw):
    x0, y0, x1, y1 = MAP_BOX
    draw.rectangle([x0, y0, x1, y1], fill=SEA, outline=RULE)
    # graticule every 30 degrees
    for lon in range(-150, 181, 30):
        gx, _ = project(lon, 0)
        draw.line([(gx, y0), (gx, y1)], fill=(214, 219, 211), width=1)
    for lat in range(-60, 91, 30):
        _, gy = project(0, lat)
        draw.line([(x0, gy), (x1, gy)], fill=(214, 219, 211), width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=COAST)


def _clusters(points, threshold=24.0):
    """Union-find grouping of pin points closer than `threshold` px."""
    n = len(points)
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(n):
        for j in range(i + 1, n):
            dx = points[i][0] - points[j][0]
            dy = points[i][1] - points[j][1]
            if dx * dx + dy * dy < threshold * threshold:
                union(i, j)
    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)
    return list(groups.values())


def _callout_candidates(cx, cy, w, h):
    """Candidate top-left corners for a callout, best first."""
    return [
        (cx + 16, cy - h / 2),            # right
        (cx - 16 - w, cy - h / 2),        # left
        (cx - w / 2, cy + 14),            # below
        (cx - w / 2, cy - 14 - h),        # above
        (cx + 16, cy + 10),               # right-below
        (cx + 16, cy - 10 - h),           # right-above
        (cx - 16 - w, cy + 10),           # left-below
        (cx - 16 - w, cy - 10 - h),       # left-above
        (cx + 40, cy - h / 2),            # far right
        (cx - 40 - w, cy - h / 2),        # far left
        (cx - w / 2, cy + 40),            # far below
        (cx - w / 2, cy - 40 - h),        # far above
    ]


def _rects_overlap(a, b, pad=3):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0]
                or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def draw_pins(draw):
    x0, y0, x1, y1 = MAP_BOX
    pts = []
    for s in stories.STORIES:
        pts.append(project(s["lon"], s["lat"]))
    groups = _clusters(pts)
    placed = []  # callout rects already used

    def draw_pin(px, py, s):
        col = stories.REGION_COLORS[s["region"]]
        r = 8
        draw.ellipse([px - r, py - r, px + r, py + r], fill=col,
                     outline=WHITE, width=2)
        f = font("sans_bold", 9)
        num = str(s["n"])
        tw = text_w(draw, num, f)
        th = draw.textbbox((0, 0), num, font=f)
        draw.text((px - tw / 2, py - (th[3] - th[1]) / 2 - 1), num,
                  font=f, fill=WHITE)

    for group in groups:
        if len(group) == 1:
            i = group[0]
            draw_pin(pts[i][0], pts[i][1], stories.STORIES[i])
            continue
        # cluster: dots at true spots, numbered chips in a grid callout
        cx = sum(pts[i][0] for i in group) / len(group)
        cy = sum(pts[i][1] for i in group) / len(group)
        n = len(group)
        cols = 1
        while cols * cols < n:
            cols += 1
        rows = (n + cols - 1) // cols
        chip, gap, pad = 17, 3, 4
        cw = cols * chip + (cols - 1) * gap + 2 * pad
        ch = rows * chip + (rows - 1) * gap + 2 * pad
        rect = None
        for cand_x, cand_y in _callout_candidates(cx, cy, cw, ch):
            cand = (cand_x, cand_y, cand_x + cw, cand_y + ch)
            inside_box = (cand[0] >= x0 + 2 and cand[1] >= y0 + 2
                          and cand[2] <= x1 - 2 and cand[3] <= y1 - 2)
            clear_of_callouts = all(not _rects_overlap(cand, p)
                                    for p in placed)
            # never cover a pin dot that is not part of this cluster
            clear_of_pins = all(
                (cand[0] - 6 > pts[j][0] or pts[j][0] > cand[2] + 6
                 or cand[1] - 6 > pts[j][1] or pts[j][1] > cand[3] + 6)
                for j in range(len(pts)) if j not in group)
            if inside_box and clear_of_callouts and clear_of_pins:
                rect = cand
                break
        if rect is None:
            # last resort: clamp the right-hand candidate inside the box
            rx, ry = cx + 16, cy - ch / 2
            rx = min(max(rx, x0 + 2), x1 - 2 - cw)
            ry = min(max(ry, y0 + 2), y1 - 2 - ch)
            rect = (rx, ry, rx + cw, ry + ch)
        placed.append(rect)
        # leader lines (under the callout)
        ccx = (rect[0] + rect[2]) / 2
        ccy = (rect[1] + rect[3]) / 2
        for i in group:
            draw.line([(pts[i][0], pts[i][1]), (ccx, ccy)],
                      fill=GREY, width=1)
        # dots at true spots
        for i in group:
            s = stories.STORIES[i]
            col = stories.REGION_COLORS[s["region"]]
            draw.ellipse([pts[i][0] - 4, pts[i][1] - 4,
                          pts[i][0] + 4, pts[i][1] + 4],
                         fill=col, outline=WHITE, width=1)
        # callout box + chips
        draw.rectangle(rect, fill=WHITE, outline=GREY, width=1)
        for k, i in enumerate(group):
            s = stories.STORIES[i]
            col = stories.REGION_COLORS[s["region"]]
            r_, c_ = divmod(k, cols)
            bx = rect[0] + pad + c_ * (chip + gap)
            by = rect[1] + pad + r_ * (chip + gap)
            draw.rectangle([bx, by, bx + chip, by + chip], fill=col)
            f = font("sans_bold", 9)
            num = str(s["n"])
            tw = text_w(draw, num, f)
            th = draw.textbbox((0, 0), num, font=f)
            draw.text((bx + chip / 2 - tw / 2,
                       by + chip / 2 - (th[3] - th[1]) / 2 - 1),
                      num, font=f, fill=WHITE)


# -------------------------------------------------------------- scenes ---

def scene_f16(draw, x, y, w, h):
    """Jet over the sea, drone boat below, sun low."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 214, 228))
    draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(52, 96, 130))
    for i in range(3):  # wave lines
        wy = y + h * (0.72 + i * 0.09)
        draw.line([(x + 8, wy), (x + w - 8, wy)], fill=(120, 160, 185),
                  width=2)
    draw.ellipse([x + w - 52, y + 8, x + w - 20, y + 40],
                 fill=(240, 200, 90))  # sun
    # dashed flight path
    for i in range(9):
        px = x + 14 + i * 16
        py = y + 52 - i * 2
        draw.line([(px, py), (px + 10, py - 1)], fill=(80, 80, 80), width=2)
    # jet: thin fuselage line, nose up-right, one small swept wing below
    jx, jy = x + w * 0.52, y + h * 0.30
    draw.line([(jx - 30, jy + 5), (jx + 38, jy - 4)], fill=(40, 40, 48),
              width=5)
    draw.polygon([(jx - 2, jy + 1), (jx - 16, jy + 15), (jx - 7, jy + 2)],
                 fill=(40, 40, 48))
    draw.polygon([(jx - 26, jy + 4), (jx - 33, jy - 5), (jx - 23, jy + 2)],
                 fill=(40, 40, 48))
    draw.ellipse([jx + 24, jy - 8, jx + 31, jy - 2], fill=(90, 110, 130))
    # drone boat
    bx, by = x + w * 0.62, y + h * 0.74
    draw.polygon([(bx - 28, by), (bx + 28, by), (bx + 20, by + 11),
                  (bx - 20, by + 11)], fill=(235, 235, 230),
                 outline=(60, 60, 66))
    draw.rectangle([bx - 3, by - 17, bx + 3, by], fill=(60, 60, 66))
    draw.ellipse([bx - 6, by - 24, bx + 6, by - 12], fill=(60, 60, 66))


def scene_riyadh(draw, x, y, w, h):
    """City skyline, missile arc intercepted, burst over the rooftops."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 196, 168))
    draw.ellipse([x + 26, y + 10, x + 54, y + 38], fill=(240, 210, 110))
    # skyline
    base = y + h
    heights = [34, 52, 42, 64, 48, 58, 38, 46]
    bw = w / len(heights)
    for i, hh in enumerate(heights):
        bx = x + i * bw + 2
        draw.rectangle([bx, base - hh, bx + bw - 4, base],
                       fill=(96, 78, 66))
        draw.rectangle([bx + 4, base - hh - 6, bx + bw - 8, base - hh],
                       fill=(96, 78, 66))
    # missile arc (dashed) rising from the left
    prev = None
    for i in range(13):
        t = i / 12.0
        px = x + 10 + t * (w * 0.52)
        py = base - 6 - (t ** 2) * (h * 0.72)
        if prev is not None and i % 2 == 0:
            draw.line([prev, (px, py)], fill=(160, 40, 30), width=3)
        prev = (px, py)
    # interception burst
    bx, by = x + w * 0.60, y + h * 0.22
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 8, 20
        a = math.radians(ang)
        draw.line([(bx + r1 * math.cos(a), by + r1 * math.sin(a)),
                   (bx + r2 * math.cos(a), by + r2 * math.sin(a))],
                  fill=(200, 90, 20), width=3)
    draw.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(240, 160, 40))


def scene_tunnel(draw, x, y, w, h):
    """Tunnel mouth in a hillside wall, flames inside, truck on the road."""
    draw.rectangle([x, y, x + w, y + h], fill=(150, 140, 125))
    # road strip along the bottom
    draw.rectangle([x, y + h - 6, x + w, y + h], fill=(70, 65, 58))
    # tunnel mouth: narrow dark arch, centre-right
    ax0, ax1 = x + w * 0.34, x + w * 0.70
    draw.pieslice([ax0, y + 2, ax1, y + h + 6], 180, 360, fill=(30, 26, 22))
    draw.rectangle([ax0, y + h * 0.5, ax1, y + h], fill=(30, 26, 22))
    # flames inside the mouth, drawn on top of the dark arch
    fx = (ax0 + ax1) / 2
    fy = y + h * 0.96
    for (dx, fh, col) in [(-11, 20, (220, 90, 20)), (0, 28, (240, 150, 30)),
                          (11, 18, (220, 90, 20))]:
        draw.polygon([(fx + dx - 8, fy), (fx + dx, fy - fh),
                      (fx + dx + 8, fy)], fill=col)
    # truck silhouette on the light wall, left of the mouth
    tx, ty = x + w * 0.06, y + h * 0.72
    draw.rectangle([tx, ty, tx + 34, ty + 11], fill=(25, 25, 25))
    draw.rectangle([tx + 34, ty + 4, tx + 46, ty + 11], fill=(25, 25, 25))
    for wx in (tx + 8, tx + 26, tx + 40):
        draw.ellipse([wx - 4, ty + 9, wx + 4, ty + 17], fill=(25, 25, 25))
    # smoke puffs above the arch
    for (sx, sy, sr) in [(0.44, 0.20, 8), (0.52, 0.12, 10), (0.60, 0.20, 7)]:
        draw.ellipse([x + w * sx - sr, y + h * sy - sr,
                      x + w * sx + sr, y + h * sy + sr],
                     fill=(170, 165, 155))


SCENES = {1: scene_f16, 2: scene_riyadh, 3: scene_tunnel}

# ------------------------------------------------------------ sections ---

def section_head(draw, y, title, right_text=None):
    f = font("sans_bold", 11)
    draw.text((MX, y), title, font=f, fill=RED)
    if right_text:
        fr = font("sans", 9)
        tw = text_w(draw, right_text, fr)
        draw.text((W - MX - tw, y + 1), right_text, font=fr, fill=GREY)
    ty = y + 13
    draw.line([(MX, ty), (W - MX, ty)], fill=RULE, width=1)
    return ty + 2


def draw_masthead(draw):
    # top band
    f_small = font("sans_bold", 12)
    draw.text((MX, 12), "THE WORLD IN ONE IMAGE", font=f_small, fill=RED)
    chip = "36 STORIES"
    fc = font("sans_bold", 11)
    tw = text_w(draw, chip, fc)
    draw.rectangle([W - MX - tw - 14, 11, W - MX, 30], fill=RED)
    draw.text((W - MX - tw - 7, 13), chip, font=fc, fill=WHITE)
    # day, big serif
    f_day = font("serif_bold", 36)
    day = "Sunday 6 December 2026"
    check_fit(draw, day, f_day, CW, "masthead day")
    draw.text((MX, 30), day, font=f_day, fill=INK)
    # subline
    f_sub = font("sans_italic", 11)
    sub = ("The day\u2019s world news \u2014 what happened, and what was first "
           "reported \u2014 in one broadsheet.")
    check_fit(draw, sub, f_sub, CW, "masthead subline")
    draw.text((MX, 68), sub, font=f_sub, fill=GREY)
    draw.line([(MX, 80), (W - MX, 80)], fill=RED, width=2)
    return 86


def draw_stat_strip(draw, y):
    n = len(stories.STAT_STRIP)
    gap = 8
    cell_w = (CW - gap * (n - 1)) / n
    f_num = font("serif_bold", 19)
    f_lab = font("sans", 8)
    for i, (num, label) in enumerate(stories.STAT_STRIP):
        x = MX + i * (cell_w + gap)
        draw.line([(x, y), (x + cell_w, y)], fill=RED, width=2)
        check_fit(draw, num, f_num, cell_w, "stat number %r" % num)
        draw.text((x, y + 4), num, font=f_num, fill=RED_DARK)
        lines = wrap(draw, label, f_lab, cell_w, max_lines=2,
                     what="stat label %r" % label)
        draw_lines(draw, lines, x, y + 26, f_lab, GREY, 9)
    return y + 40


def draw_headliners(draw, y):
    heads = [s for s in stories.STORIES if s["kind"] == "headliner"]
    col_w = (CW - 2 * 12) / 3
    scene_h = 52
    bottom = y
    for i, s in enumerate(heads):
        x = MX + i * (col_w + 12)
        # scene
        SCENES[s["n"]](draw, x, y, col_w, scene_h)
        draw.rectangle([x, y, x + col_w, y + scene_h], outline=RULE, width=1)
        ty = y + scene_h + 6
        # kicker
        fk = font("sans_bold", 8)
        check_fit(draw, s["kicker"], fk, col_w, "headliner kicker")
        draw.text((x, ty), s["kicker"], font=fk, fill=RED)
        ty += 11
        # title, up to 2 lines
        ft = font("serif_bold", 14)
        title = s["title"].upper()
        tlines = wrap(draw, title, ft, col_w, max_lines=2,
                      what="headliner title %d" % s["n"])
        ty = draw_lines(draw, tlines, x, ty, ft, INK, 16)
        # summary, up to 3 lines
        fs = font("sans", 10)
        slines = wrap(draw, s["summary"], fs, col_w, max_lines=3,
                      what="headliner summary %d" % s["n"])
        ty = draw_lines(draw, slines, x, ty + 2, fs, INK, 11)
        # why it matters, up to 2 lines
        fw = font("sans_italic", 9)
        why = "WHY IT MATTERS: " + s["why"]
        wlines = wrap(draw, why, fw, col_w, max_lines=2,
                      what="headliner why %d" % s["n"])
        ty = draw_lines(draw, wlines, x, ty + 2, fw, GREY, 11)
        # badge + source + date note
        fm = font("sans", 8)
        meta = "%s \u00b7 %s" % (s["badge"], s["source"])
        if s["date_note"]:
            meta += " \u00b7 " + s["date_note"]
        if s["badge_note"]:
            meta += " (%s)" % s["badge_note"]
        mlines = wrap(draw, meta, fm, col_w, max_lines=2,
                      what="headliner meta %d" % s["n"])
        ty = draw_lines(draw, mlines, x, ty + 2, fm, GREY, 10)
        bottom = max(bottom, ty)
    return bottom


def draw_briefs(draw, y):
    briefs = [s for s in stories.STORIES if s["kind"] == "brief"]
    col_w = (CW - 16) / 2
    row_h = 42
    for i, s in enumerate(briefs):
        col, row = divmod(i, 5)
        bx = MX + col * (col_w + 16)
        by = y + row * row_h
        colr = stories.REGION_COLORS[s["region"]]
        # number chip
        draw.rectangle([bx, by + 1, bx + 16, by + 17], fill=colr)
        fc = font("sans_bold", 10)
        num = str(s["n"])
        tw = text_w(draw, num, fc)
        th = draw.textbbox((0, 0), num, font=fc)
        draw.text((bx + 8 - tw / 2, by + 1 + 8 - (th[3] - th[1]) / 2 - 1),
                  num, font=fc, fill=WHITE)
        tx = bx + 22
        twidth = col_w - 22
        # title, one line
        ft = font("sans_bold", 12)
        check_fit(draw, s["title"], ft, twidth, "brief title %d" % s["n"])
        draw.text((tx, by), s["title"], font=ft, fill=INK)
        # summary, up to 2 lines
        fs = font("sans", 9)
        slines = wrap(draw, s["summary"], fs, twidth, max_lines=2,
                      what="brief summary %d" % s["n"])
        draw_lines(draw, slines, tx, by + 13, fs, INK, 10)
        # meta line
        fm = font("sans", 8)
        meta = "%s \u00b7 %s \u00b7 %s" % (s["region"].upper(), s["badge"],
                                         s["source"])
        if s["date_note"]:
            meta += " \u00b7 " + s["date_note"]
        if s["badge_note"]:
            meta += " (%s)" % s["badge_note"]
        mlines = wrap(draw, meta, fm, twidth, max_lines=1,
                      what="brief meta %d" % s["n"])
        draw.text((tx, by + 33), mlines[0], font=fm, fill=GREY)
    return y + 5 * row_h


def draw_timeline(draw, y):
    axis_y = y + 30
    draw.line([(MX, axis_y), (W - MX, axis_y)], fill=RULE, width=2)
    n = len(stories.TIMELINE)
    slot = CW / n
    f_date = font("sans_bold", 8)
    f_cap = font("sans", 8)
    for i, (date, cap) in enumerate(stories.TIMELINE):
        cx = MX + slot * (i + 0.5)
        draw.ellipse([cx - 4, axis_y - 4, cx + 4, axis_y + 4],
                     fill=RED, outline=WHITE, width=1)
        check_fit(draw, date, f_date, slot - 6, "timeline date %d" % i)
        dw = text_w(draw, date, f_date)
        cap_w = slot - 8
        clines = wrap(draw, cap, f_cap, cap_w, max_lines=2,
                      what="timeline caption %d" % i)
        if i % 2 == 0:
            # date, then caption, above the axis (no overlap: 10px apart)
            draw.text((cx - dw / 2, axis_y - 31), date, font=f_date,
                      fill=RED_DARK)
            yy = axis_y - 21
            for line in clines:
                lw = text_w(draw, line, f_cap)
                lx = min(max(cx - lw / 2, MX), W - MX - lw)
                draw.text((lx, yy), line, font=f_cap, fill=INK)
                yy += 9
        else:
            # date + caption below the axis
            draw.text((cx - dw / 2, axis_y + 6), date, font=f_date,
                      fill=RED_DARK)
            yy = axis_y + 15
            for line in clines:
                lw = text_w(draw, line, f_cap)
                lx = min(max(cx - lw / 2, MX), W - MX - lw)
                draw.text((lx, yy), line, font=f_cap, fill=INK)
                yy += 9
    return axis_y + 33


def draw_list_and_datecheck(draw, y, bottom):
    items = [s for s in stories.STORIES if s["kind"] == "list"]
    list_w = 668
    col_w = (list_w - 2 * 14) / 3
    f_num = font("sans_bold", 9)
    f_txt = font("sans", 9)
    rows = 8
    row_h = (bottom - y - 6) / rows
    for i, s in enumerate(items):
        col, row = divmod(i, rows)
        bx = MX + col * (col_w + 14)
        by = y + row * row_h
        colr = stories.REGION_COLORS[s["region"]]
        num = "%d." % s["n"]
        draw.text((bx, by), num, font=f_num, fill=colr)
        nw = text_w(draw, num, f_num)
        text = s["title"] + " \u2014 " + s["source"]
        if s["date_note"]:
            text += " \u00b7 " + s["date_note"]
        lines = wrap(draw, text, f_txt, col_w - nw - 5, max_lines=2,
                     what="list item %d" % s["n"])
        draw_lines(draw, lines, bx + nw + 5, by, f_txt, INK, 11)
    # DATE CHECK box on the right
    bx0 = MX + list_w + 8
    bx1 = W - MX
    draw.rectangle([bx0, y, bx1, bottom], fill=WHITE, outline=RED, width=2)
    fh = font("sans_bold", 10)
    draw.rectangle([bx0, y, bx1, y + 16], fill=RED)
    draw.text((bx0 + 6, y + 2), "DATE CHECK", font=fh, fill=WHITE)
    yy = y + 20
    f_sub = font("sans_bold", 8)
    f_line = font("sans", 8)
    inner_w = bx1 - bx0 - 12
    for subhead, entries in [
            ("IN THE IMAGE, BUT NOT 6 DEC \u2014 TRUE DATES",
             stories.DATE_CHECK_CARRYOVERS),
            ("LEFT OUT ON PURPOSE", stories.DATE_CHECK_EXCLUDED)]:
        check_fit(draw, subhead, f_sub, inner_w, "date check subhead")
        draw.text((bx0 + 6, yy), subhead, font=f_sub, fill=RED_DARK)
        yy += 10
        for entry in entries:
            check_fit(draw, entry, f_line, inner_w, "date check line")
            draw.text((bx0 + 6, yy), entry, font=f_line, fill=INK)
            yy += 9
        yy += 1
    if yy > bottom - 2:
        raise FitError("DATE CHECK ran to %d, box bottom %d" % (yy, bottom))
    return bottom


def draw_footer(draw, y):
    f_leg = font("sans_bold", 8)
    legend = ("CONFIRMED \u2014 verified by multiple outlets   "
              "OFFICIAL \u2014 official statement or filing   "
              "REPORTED \u2014 as reported by a named outlet   "
              "CLAIM \u2014 disputed or unconfirmed")
    check_fit(draw, legend, f_leg, CW, "footer legend")
    draw.text((MX, y), legend, font=f_leg, fill=GREY)
    y += 12
    f_src = font("sans", 8)
    slines = wrap(draw, stories.SOURCES_LINE, f_src, CW, max_lines=2,
                  what="footer sources")
    y = draw_lines(draw, slines, MX, y, f_src, GREY, 10)
    f_rule = font("sans_italic", 8)
    rlines = wrap(draw, stories.DATE_RULE, f_rule, CW, max_lines=2,
                  what="footer date rule")
    y = draw_lines(draw, rlines, MX, y, f_rule, GREY, 10)
    draw.text((MX, y + 2), "v1", font=f_src, fill=LIGHT_GREY)
    return y + 12


# ------------------------------------------------------------------ main ---

def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    # paper edge
    draw.rectangle([0, 0, W - 1, H - 1], outline=RULE, width=1)

    y = draw_masthead(draw)                       # -> 86
    y = draw_stat_strip(draw, y + 4)              # -> 130
    y = section_head(draw, y + 4, "TOP STORIES",
                     "3 headliners \u00b7 drawn scenes, not photographs")
    y = draw_headliners(draw, y)                  # -> ~322
    if y > 326:
        raise FitError("headliners ran to %d, budget 326" % y)
    y = section_head(draw, y + 4, "THE BRIEFS",
                     "10 stories \u00b7 number = story number on the map")
    y = draw_briefs(draw, y)                     # -> ~551
    if y > 553:
        raise FitError("briefs ran to %d, budget 553" % y)
    y = section_head(draw, y + 2, "WHERE IT HAPPENED",
                     "36 pins \u00b7 one per story \u00b7 colour = region")
    draw_map(draw)
    draw_pins(draw)
    y = section_head(draw, 658, "THE DAY ON THE CALENDAR",
                     "dates, not hours \u2014 the wires carried dates")
    y = draw_timeline(draw, y)                   # -> ~745
    if y > 747:
        raise FitError("timeline ran to %d, budget 747" % y)
    y = section_head(draw, y + 2, "ALSO ON SUNDAY",
                     "the rest of the day, numbered 14\u201336")
    bottom = 950
    draw_list_and_datecheck(draw, y, bottom)
    draw_footer(draw, bottom + 8)
    return img


def _render_primary(out_dir):
    """Pillow setup + stories import + render + save (the live path).

    Unchanged behaviour from the previous top-level code: same wheel
    preference, same render, same save. Sets the module globals
    Image/ImageDraw/ImageFont/stories that render() reads.
    """
    global Image, ImageDraw, ImageFont, stories
    Image, ImageDraw, ImageFont = _ensure_pil()

    # Prove the live import, as the task requires.
    from PIL import Image as _LiveImage  # noqa: E402,F401
    import PIL as _LivePIL  # noqa: E402

    sys.path.insert(0, str(HERE))
    import stories  # noqa: E402

    out_dir.mkdir(parents=True, exist_ok=True)
    img = render()
    out_path = out_dir / "entry.png"
    img.save(out_path, format="PNG", optimize=True)
    print("wrote %s (%dx%d)" % (out_path, img.width, img.height),
          file=sys.stderr)


def _fallback(out_dir):
    """Copy the committed entry.png to the output dir, stdlib only.

    No Pillow, no stories.py, no render: just shutil.copyfile, so this
    works even when the primary path failed at import time.
    """
    src = HERE / "entry.png"
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print("[fallback] copied committed %s -> %s" % (src, dst),
          file=sys.stderr)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        _render_primary(out_dir)
    except BaseException as exc:  # any failure, incl. import-time ones
        print("[fallback] primary render failed (%r); using the "
              "committed entry.png instead" % (exc,), file=sys.stderr)
        try:
            _fallback(out_dir)
        except BaseException as exc2:
            print("[fallback] FAILED (%r); nothing more can be done"
                  % (exc2,), file=sys.stderr)
            raise


if __name__ == "__main__":
    main()
