#!/usr/bin/env python3
"""One-day world news image: Friday 27 November 2026.

Draws a newspaper front page summarising the day's six biggest stories
plus two footer items, using only the Python standard library. The image
is 1024x1024, deterministic, and written to $MAKEFUN_OUTPUT_DIR/entry.png
(or ./out/entry.png).

Stories (all reported on 27 November 2026):
  1. Macy's 100th Thanksgiving Day Parade postponed to Saturday, the first
     postponement in its 100-year history, as a nor'easter battered the
     US East Coast; about 900,000 without power.
  2. Zelenskyy warns Russia is completing preparations for a new mass
     strike on Ukraine's energy and logistics infrastructure.
  3. Bangchak oil refinery blast and fire in Bangkok: 9 injured, 3 critical.
  4. Cairo Ring Road fuel-tanker fire: 31 dead, 21 injured, driver detained.
  5. Black Friday: Adobe forecasts a record $12.9bn in US online spending
     (+9.2%); 126 million Americans expected to shop.
  6. UK net migration fell to 77,000 in the year to June 2026, the lowest
     since 1997 outside the pandemic.
Footer: EU leaders split over a 45bn euro loan to Ukraine; the Pittsburgh
Steelers released quarterback Aaron Rodgers.
"""

import os
import struct
import zlib

W = 1024
H = 1024

# ---- palette -----------------------------------------------------------
PAPER = (246, 241, 230)
INK = (24, 24, 40)
NAVY = (18, 32, 61)
NAVY2 = (28, 48, 88)
RED = (193, 18, 31)
RED2 = (230, 57, 70)
GOLD = (233, 196, 106)
SKY = (90, 107, 124)
SKY_DARK = (52, 66, 84)
CLOUD = (70, 82, 100)
RAIN = (160, 180, 200)
WHITE = (255, 255, 255)
CREAM = (252, 248, 238)
ORANGE = (244, 140, 20)
FLAME = (255, 190, 40)
SMOKE = (60, 60, 66)
GREY = (120, 120, 126)
TEAL = (18, 110, 110)
GREEN = (46, 125, 50)

# ---- 5x7 bitmap font (capitals, digits, punctuation) -------------------
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "00000", "00100", "01000"),
    ":": ("00000", "00100", "00000", "00000", "00000", "00100", "00000"),
    ";": ("00000", "00100", "00000", "00000", "00100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    # Euro sign, drawn as a C with two bars.
    "E2": ("00110", "01001", "10000", "11110", "10000", "01001", "00110"),
    # Bullet / dot.
    "B2": ("00000", "00000", "00000", "01110", "01110", "00000", "00000"),
}

# ---- raster ------------------------------------------------------------
buf = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = c[0]
        buf[i + 1] = c[1]
        buf[i + 2] = c[2]


def fill_rect(x, y, w, h, c):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            buf[i] = c[0]
            buf[i + 1] = c[1]
            buf[i + 2] = c[2]


def rect_outline(x, y, w, h, c, t=2):
    fill_rect(x, y, w, t, c)
    fill_rect(x, y + h - t, w, t, c)
    fill_rect(x, y, t, h, c)
    fill_rect(x + w - t, y, t, h, c)


def line(x0, y0, x1, y1, c, thick=1):
    dx = x1 - x0
    dy = y1 - y0
    steps = max(abs(dx), abs(dy), 1)
    r = max(1, thick // 2)
    for s in range(steps + 1):
        x = x0 + dx * s // steps
        y = y0 + dy * s // steps
        for ox in range(-r, r + 1):
            for oy in range(-r, r + 1):
                if ox * ox + oy * oy <= r * r:
                    set_px(x + ox, y + oy, c)


def circle(cx, cy, r, c):
    for yy in range(cy - r, cy + r + 1):
        dx = int((r * r - (yy - cy) * (yy - cy)) ** 0.5) if abs(yy - cy) <= r else 0
        fill_rect(cx - dx, yy, dx * 2 + 1, 1, c)


def ellipse(cx, cy, rx, ry, c):
    for yy in range(cy - ry, cy + ry + 1):
        t = (yy - cy) / ry if ry else 0
        if abs(t) > 1:
            continue
        dx = int(rx * (1 - t * t) ** 0.5)
        fill_rect(cx - dx, yy, dx * 2 + 1, 1, c)


def poly(points, c):
    # Scanline fill for a simple polygon.
    ys = [p[1] for p in points]
    for yy in range(max(0, min(ys)), min(H - 1, max(ys)) + 1):
        xs = []
        n = len(points)
        for k in range(n):
            x0, y0 = points[k]
            x1, y1 = points[(k + 1) % n]
            if (y0 <= yy < y1) or (y1 <= yy < y0):
                t = (yy - y0) / (y1 - y0) if y1 != y0 else 0
                xs.append(int(x0 + t * (x1 - x0)))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            fill_rect(xs[k], yy, xs[k + 1] - xs[k] + 1, 1, c)


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(x, y, scale, s, c, bold=False):
    """Draw text with the 5x7 font. The euro sign is the single
    character U+20AC and the bullet U+2022; both map to special glyphs."""
    cx = x
    for ch in s:
        if ch == "\u20ac":
            glyph = FONT["E2"]
        elif ch == "\u2022":
            glyph = FONT["B2"]
        else:
            glyph = FONT.get(ch.upper(), FONT[" "])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == "1":
                    fill_rect(cx + col * scale, y + row * scale, scale, scale, c)
                    if bold:
                        fill_rect(cx + col * scale + 1, y + row * scale, scale, scale, c)
        cx += 6 * scale
    return cx


def draw_text_center(x0, x1, y, scale, s, c, bold=False):
    w = text_width(s, scale)
    draw_text(x0 + (x1 - x0 - w) // 2, y, scale, s, c, bold)


# ---- PNG encoding ------------------------------------------------------
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png():
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y * W * 3:(y + 1) * W * 3]
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + _chunk(b"IEND", b"")
    )


# ---- scene helpers -----------------------------------------------------
def panel(x, y, w, h, accent):
    fill_rect(x, y, w, h, CREAM)
    rect_outline(x, y, w, h, INK, 3)
    fill_rect(x, y, w, 10, accent)


def skyline(x, y, w, h, base, win):
    """Simple city skyline of dark buildings with lit windows."""
    fill_rect(x, y, w, h, base)
    bx = x + 6
    while bx < x + w - 14:
        bw = 26 + ((bx * 7) % 18)
        bh = h // 3 + ((bx * 13) % (h * 2 // 3))
        by = y + h - bh
        fill_rect(bx, by, bw, bh, (30, 44, 66))
        for wy in range(by + 6, y + h - 6, 12):
            for wx in range(bx + 4, bx + bw - 4, 10):
                if (wx * 3 + wy * 5) % 7 < 3:
                    fill_rect(wx, wy, 4, 5, win)
        bx += bw + 6


def storm_clouds(x, y, w):
    for cx, cy, r in ((x + 60, y + 18, 34), (x + 130, y + 8, 42),
                      (x + 210, y + 20, 36), (x + 280, y + 10, 40),
                      (x + 350, y + 22, 32)):
        circle(cx, cy, r, CLOUD)
        circle(cx + r // 2, cy + 8, r - 8, CLOUD)


def rain_lines(x, y, w, h):
    for i in range(0, w, 22):
        rx = x + i + (y % 7)
        line(rx, y + 6, rx - 8, y + h - 8, RAIN, 2)


def draw_balloon(cx, cy, rx, ry):
    ellipse(cx, cy, rx, ry, RED)
    ellipse(cx, cy, rx - 8, ry - 6, RED2)
    # White vertical stripes.
    for off in (-rx // 2, 0, rx // 2):
        ellipse(cx + off, cy, 7, ry - 10, WHITE)
    # Face: two eyes and a smile.
    circle(cx - rx // 3, cy - ry // 4, 6, INK)
    circle(cx + rx // 3, cy - ry // 4, 6, INK)
    line(cx - rx // 4, cy + ry // 3, cx + rx // 4, cy + ry // 3, INK, 3)
    # Tether lines to the ground.
    line(cx - rx // 2, cy + ry - 4, cx - rx // 2 - 14, cy + ry + 46, INK, 2)
    line(cx + rx // 2, cy + ry - 4, cx + rx // 2 + 14, cy + ry + 46, INK, 2)


def power_pylon(x, y, h):
    """Electricity pylon silhouette."""
    line(x, y, x + 14, y - h, INK, 4)
    line(x + 28, y, x + 14, y - h, INK, 4)
    line(x - 12, y - h + 12, x + 40, y - h + 12, INK, 4)
    line(x - 8, y - h + 26, x + 36, y - h + 26, INK, 3)
    line(x, y - h + 12, x + 28, y - h + 26, INK, 2)
    line(x + 28, y - h + 12, x, y - h + 26, INK, 2)
    # Power lines sagging away, kept inside the picture.
    line(x - 12, y - h + 12, x - 70, y - h + 30, INK, 2)
    line(x + 40, y - h + 12, x + 70, y - h + 30, INK, 2)


def missile_arc(x, y, length, c):
    line(x, y, x + length // 2, y - 46, c, 5)
    line(x + length // 2, y - 46, x + length, y - 18, c, 5)
    circle(x + length, y - 18, 7, FLAME)
    circle(x, y, 5, WHITE)


def shopping_bag(x, y, w, h, c):
    poly([(x, y), (x + w, y), (x + w - 6, y + h), (x + 6, y + h)], c)
    line(x + w // 3, y, x + w // 3, y - 12, INK, 3)
    line(x + 2 * w // 3, y, x + 2 * w // 3, y - 12, INK, 3)
    line(x + w // 3, y - 12, x + 2 * w // 3, y - 12, INK, 3)


def refinery(x, y, w, h):
    fill_rect(x, y, w, h, (38, 42, 52))
    for tx, tw, th in ((x + 18, 26, 70), (x + 62, 34, 88), (x + 116, 24, 64),
                       (x + 160, 40, 92), (x + 220, 28, 74)):
        fill_rect(tx, y + h - th, tw, th, (70, 76, 88))
        ellipse(tx + tw // 2, y + h - th, tw // 2, 6, (96, 102, 116))
        fill_rect(tx + 4, y + h - th + 18, tw - 8, 4, GOLD)
    # Flame above the tallest tower, kept inside the picture.
    top = y + h - 92
    poly([(x + 168, top), (x + 180, top - 16), (x + 192, top)], ORANGE)
    circle(x + 180, top - 12, 9, FLAME)
    circle(x + 206, top + 4, 10, SMOKE)


def tanker_fire(x, y, w, h):
    fill_rect(x, y, w, h, (44, 40, 52))
    # Road.
    fill_rect(x, y + h - 22, w, 22, (30, 30, 34))
    for dx in range(x + 8, x + w - 8, 34):
        fill_rect(dx, y + h - 12, 18, 4, GOLD)
    # Overturned tanker.
    ttop = y + h - 66
    ellipse(x + w // 2, y + h - 46, 62, 20, (150, 158, 168))
    fill_rect(x + w // 2 - 62, y + h - 52, 124, 12, (120, 126, 136))
    circle(x + w // 2 - 38, y + h - 28, 10, INK)
    circle(x + w // 2 + 38, y + h - 28, 10, INK)
    # Flames rising from the tanker, kept inside the picture.
    poly([(x + w // 2 - 70, ttop), (x + w // 2 - 52, ttop - 22),
          (x + w // 2 - 30, ttop)], ORANGE)
    poly([(x + w // 2 - 10, ttop), (x + w // 2 + 8, ttop - 26),
          (x + w // 2 + 28, ttop)], FLAME)
    poly([(x + w // 2 + 34, ttop), (x + w // 2 + 52, ttop - 18),
          (x + w // 2 + 70, ttop)], ORANGE)


def bar_chart(x, y, w, h, bars):
    """bars: list of (value label, year label, value, colour). The value
    sits above its bar, the year below it."""
    top = max(v for _, _, v, _ in bars)
    bw = w // (len(bars) * 2 + 1)
    for i, (vlabel, ylabel, value, c) in enumerate(bars):
        bx = x + bw * (2 * i + 1)
        bh = max(10, int((h - 34) * value / top))
        fill_rect(bx, y + h - 30 - bh, bw, bh, c)
        rect_outline(bx, y + h - 30 - bh, bw, bh, INK, 2)
        draw_text_center(bx - 20, bx + bw + 20, y + h - 52 - bh, 2, vlabel,
                         INK, True)
        draw_text_center(bx - 20, bx + bw + 20, y + h - 26, 2, ylabel,
                         INK, False)
    line(x, y + h - 30, x + w, y + h - 30, INK, 3)


# ---- layout ------------------------------------------------------------
def draw():
    fill_rect(0, 0, W, H, PAPER)

    # Header: the day, named loud.
    fill_rect(0, 0, W, 142, NAVY)
    fill_rect(0, 138, W, 4, GOLD)
    draw_text_center(0, W, 16, 3, "THE WORLD IN ONE DAY", GOLD, True)
    draw_text_center(0, W, 48, 8, "27 NOVEMBER 2026", WHITE, True)
    draw_text_center(0, W, 116, 2, "FRIDAY - SIX STORIES FROM AROUND THE WORLD",
                     (200, 210, 225))

    # ---- Lead story: Macy's parade postponed ---------------------------
    lx, ly, lw, lh = 16, 158, 992, 272
    panel(lx, ly, lw, lh, RED)
    # Storm picture on the left.
    px, py, pw, ph = lx + 12, ly + 22, 400, 238
    fill_rect(px, py, pw, ph, SKY_DARK)
    storm_clouds(px, py, pw)
    skyline(px, py + 108, pw, 130, SKY_DARK, GOLD)
    draw_balloon(px + 200, py + 78, 74, 52)
    rain_lines(px, py, pw, ph)
    draw_text(px + 10, py + ph - 24, 2, "NEW YORK", WHITE, True)
    # Text on the right.
    tx = lx + 440
    draw_text(tx, ly + 30, 5, "PARADE", RED, True)
    draw_text(tx, ly + 68, 5, "POSTPONED", RED, True)
    draw_text(tx, ly + 116, 3, "MACY'S 100TH THANKSGIVING", INK, True)
    draw_text(tx, ly + 140, 3, "PARADE MOVES TO SATURDAY", INK, True)
    for i, ln in enumerate((
            "FIRST POSTPONEMENT IN ITS",
            "100-YEAR HISTORY, AS A",
            "NOR'EASTER BATTERS THE US",
            "EAST COAST. 900,000",
            "WITHOUT POWER.")):
        draw_text(tx, ly + 176 + i * 18, 2, ln, INK)

    # ---- Row 2: three stories ------------------------------------------
    ry, rh = 446, 268
    pw2 = 320
    # Ukraine.
    ux = 16
    panel(ux, ry, pw2, rh, NAVY2)
    fill_rect(ux + 10, ry + 20, pw2 - 20, 118, (16, 24, 48))
    missile_arc(ux + 26, ry + 108, 130, ORANGE)
    missile_arc(ux + 150, ry + 118, 110, RED2)
    power_pylon(ux + 230, ry + 130, 60)
    circle(ux + 60, ry + 40, 4, WHITE)
    circle(ux + 110, ry + 30, 3, WHITE)
    circle(ux + 200, ry + 34, 4, WHITE)
    draw_text(ux + 14, ry + 148, 3, "NEW MASS", INK, True)
    draw_text(ux + 14, ry + 172, 3, "STRIKE FEARED", INK, True)
    for i, ln in enumerate((
            "ZELENSKYY: RUSSIA READIES",
            "A NEW MASS STRIKE ON",
            "ENERGY. CREWS RACE TO",
            "RESTORE POWER.")):
        draw_text(ux + 14, ry + 200 + i * 16, 2, ln, INK)

    # Black Friday.
    bx = 352
    panel(bx, ry, pw2, rh, TEAL)
    fill_rect(bx + 10, ry + 20, pw2 - 20, 118, (214, 240, 232))
    shopping_bag(bx + 52, ry + 96, 62, 42, RED)
    shopping_bag(bx + 138, ry + 88, 72, 50, TEAL)
    shopping_bag(bx + 232, ry + 98, 56, 40, GOLD)
    draw_text_center(bx, bx + pw2, ry + 30, 6, "$12.9BN", INK, True)
    draw_text(bx + 14, ry + 148, 3, "BLACK FRIDAY", INK, True)
    draw_text(bx + 14, ry + 172, 3, "RECORD", INK, True)
    for i, ln in enumerate((
            "ADOBE FORECASTS A RECORD",
            "$12.9BN ONLINE IN US,",
            "+9.2%. 126M AMERICANS",
            "SET TO SHOP TODAY.")):
        draw_text(bx + 14, ry + 200 + i * 16, 2, ln, INK)

    # Bangkok refinery.
    kx = 688
    panel(kx, ry, pw2, rh, ORANGE)
    fill_rect(kx + 10, ry + 20, pw2 - 20, 118, (40, 44, 54))
    refinery(kx + 14, ry + 24, pw2 - 28, 110)
    draw_text(kx + 14, ry + 148, 3, "BANGKOK BLAST", INK, True)
    for i, ln in enumerate((
            "REFINERY FIRE: 9 HURT,",
            "3 CRITICAL. RESIDENTS",
            "EVACUATED. ALL",
            "PRODUCTION HALTED.")):
        draw_text(kx + 14, ry + 200 + i * 16, 2, ln, INK)

    # ---- Row 3: two stories --------------------------------------------
    ry3, rh3 = 730, 222
    pw3 = 488
    # Cairo.
    cx = 16
    panel(cx, ry3, pw3, rh3, RED)
    fill_rect(cx + 10, ry3 + 20, pw3 - 20, 96, (44, 40, 52))
    tanker_fire(cx + 14, ry3 + 24, pw3 - 28, 88)
    draw_text(cx + 14, ry3 + 130, 4, "CAIRO TANKER FIRE", INK, True)
    for i, ln in enumerate((
            "31 DEAD, 21 HURT AS A FUEL TANKER",
            "OVERTURNED AND BURNED ON THE RING ROAD.",
            "DRIVER DETAINED.")):
        draw_text(cx + 14, ry3 + 168 + i * 17, 2, ln, INK)

    # UK migration.
    mx = 520
    panel(mx, ry3, pw3, rh3, GREEN)
    bar_chart(mx + 24, ry3 + 26, pw3 - 48, 96,
              (("944K", "2023", 944, (120, 120, 126)),
               ("204K", "2025", 204, TEAL),
               ("77K", "2026", 77, GREEN)))
    draw_text(mx + 10, ry3 + 130, 4, "UK MIGRATION PLUNGES", INK, True)
    for i, ln in enumerate((
            "NET MIGRATION FELL TO 77,000 -",
            "LOWEST SINCE 1997 OUTSIDE THE PANDEMIC.")):
        draw_text(mx + 14, ry3 + 168 + i * 17, 2, ln, INK)

    # ---- Footer: two more stories --------------------------------------
    fill_rect(0, 968, W, 56, NAVY)
    fill_rect(0, 968, W, 4, GOLD)
    draw_text_center(
        0, W, 986, 2,
        "ALSO: EU SPLIT OVER 45BN EURO UKRAINE LOAN - STEELERS RELEASE QB AARON RODGERS",
        WHITE, True)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    draw()
    data = encode_png()
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
