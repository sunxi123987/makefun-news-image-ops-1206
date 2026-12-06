#!/usr/bin/env python3
"""The World in One Page — Sunday 6 December 2026.

Builds a single newspaper-style page (1024x1024 PNG) summing up the world
news of Sunday 6 December 2026. All stories were verified against news
reported on 6 December 2026; each card names its source and the date.

Runs with no network. Writes /output/entry.png (or the path in argv[1]).
Deterministic: same input -> same bytes.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))

PAPER = (251, 247, 239)
INK = (22, 32, 48)
NAVY = (31, 58, 95)
RED = (180, 35, 24)
GRAY = (96, 96, 96)
LIGHTGRAY = (150, 148, 140)
CARD_BG = (255, 255, 255)
CARD_BORDER = (216, 210, 196)
RULE = (31, 58, 95)

ACCENTS = {
    "defence": (31, 58, 95),
    "africa": (180, 35, 24),
    "economy": (15, 118, 110),
    "china": (180, 83, 9),
    "ukraine": (91, 74, 138),
    "climate": (46, 125, 50),
}
TINTS = {
    "defence": (226, 234, 244),
    "africa": (247, 230, 228),
    "economy": (224, 242, 240),
    "china": (250, 238, 224),
    "ukraine": (236, 232, 247),
    "climate": (229, 243, 231),
}


def font_path(name):
    bundled = os.path.join(BASE, "fonts", name)
    if os.path.exists(bundled):
        return bundled
    for cand in (
        "/usr/share/fonts/truetype/dejavu/" + name,
        "/usr/share/fonts/truetype/liberation/" + name,
    ):
        if os.path.exists(cand):
            return cand
    return None


def load(name, size):
    p = font_path(name)
    if p:
        return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


SERIF_B = lambda s: load("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: load("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: load("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS = lambda s: load("DejaVuSans.ttf", s)               # noqa: E731
SANS_O = lambda s: load("NotoSans-Italic.ttf", s)     # noqa: E731


def wrap(text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if font.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_scene(d, x0, y0, w, h):
    """Flat-vector dusk scene: the Strait of Hormuz, tankers burning."""
    horizon = y0 + int(h * 0.62)
    # sky gradient: warm dusk
    bands = 48
    for i in range(bands):
        t = i / (bands - 1)
        col = lerp((247, 211, 150), (224, 138, 90), t)
        yy = y0 + int(h * 0.62 * i / bands)
        y1 = y0 + int(h * 0.62 * (i + 1) / bands)
        d.rectangle([x0, yy, x0 + w, y1], fill=col)
    # sun disc
    sx, sy, sr = x0 + int(w * 0.72), y0 + int(h * 0.30), 30
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 243, 214))
    # distant headland (Omani coast, right)
    d.polygon(
        [
            (x0 + w, horizon),
            (x0 + w, horizon - 26),
            (x0 + int(w * 0.86), horizon - 12),
            (x0 + int(w * 0.80), horizon),
        ],
        fill=(58, 74, 92),
    )
    # sea gradient
    for i in range(24):
        t = i / 23
        col = lerp((46, 110, 142), (23, 66, 96), t)
        yy = horizon + int((y0 + h - horizon) * i / 24)
        y1 = horizon + int((y0 + h - horizon) * (i + 1) / 24)
        d.rectangle([x0, yy, x0 + w, y1], fill=col)
    # wave glints
    for gx, gy, gl in (
        (0.12, 0.72, 70), (0.38, 0.80, 90), (0.62, 0.74, 60),
        (0.82, 0.86, 80), (0.25, 0.90, 70), (0.55, 0.93, 90),
    ):
        d.line(
            [(x0 + int(w * gx), y0 + int(h * gy)),
             (x0 + int(w * gx) + gl, y0 + int(h * gy))],
            fill=(127, 179, 204), width=2,
        )
    # tankers: (x fraction, scale, burning?)
    for fx, sc, burn in ((0.10, 1.0, True), (0.42, 0.78, True), (0.68, 0.62, False)):
        tx = x0 + int(w * fx)
        ty = horizon - int(26 * sc)
        hull_w, hull_h = int(150 * sc), int(16 * sc)
        d.rectangle([tx, ty, tx + hull_w, ty + hull_h], fill=(27, 40, 56))
        # bow
        d.polygon(
            [(tx + hull_w, ty), (tx + hull_w + int(18 * sc), ty + hull_h // 2),
             (tx + hull_w, ty + hull_h)],
            fill=(27, 40, 56),
        )
        # bridge tower + funnel
        bx = tx + int(108 * sc)
        d.rectangle([bx, ty - int(20 * sc), bx + int(18 * sc), ty], fill=(27, 40, 56))
        d.rectangle(
            [tx + int(30 * sc), ty - int(14 * sc), tx + int(42 * sc), ty],
            fill=(27, 40, 56),
        )
        if burn:
            # flame
            fx0 = tx + int(52 * sc)
            d.polygon(
                [(fx0, ty - int(4 * sc)), (fx0 + int(9 * sc), ty - int(26 * sc)),
                 (fx0 + int(18 * sc), ty - int(4 * sc))],
                fill=(249, 115, 22),
            )
            d.polygon(
                [(fx0 + int(4 * sc), ty - int(4 * sc)),
                 (fx0 + int(9 * sc), ty - int(18 * sc)),
                 (fx0 + int(14 * sc), ty - int(4 * sc))],
                fill=(253, 224, 71),
            )
    # smoke columns (semi-transparent grey puffs)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for fx, sc in ((0.10, 1.0), (0.42, 0.78)):
        cx = x0 + int(w * fx) + int(61 * sc)
        cy = horizon - int(26 * sc) - int(24 * sc)
        for dx, dy, r in ((-14, 6, 15), (0, -6, 18), (14, 4, 14), (2, -20, 13)):
            od.ellipse(
                [cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                fill=(107, 114, 128, 150),
            )
    return overlay


def draw_icon(d, cx, cy, kind, color):
    """Small flat pictogram centred at (cx, cy) inside a tinted disc."""
    r = 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TINTS[kind])
    if kind == "defence":  # jet silhouette
        d.polygon(
            [(cx - 20, cy + 2), (cx + 4, cy - 4), (cx + 20, cy - 2),
             (cx + 4, cy + 3), (cx - 2, cy + 10), (cx - 8, cy + 4)],
            fill=color,
        )
        d.polygon([(cx - 2, cy - 10), (cx + 2, cy - 10), (cx + 1, cy - 2),
                   (cx - 3, cy - 2)], fill=color)
    elif kind == "africa":  # ballot box + marble
        d.rectangle([cx - 14, cy - 4, cx + 14, cy + 14], fill=color)
        d.rectangle([cx - 17, cy - 10, cx + 17, cy - 4], fill=color)
        d.ellipse([cx - 5, cy - 20, cx + 5, cy - 10], fill=RED)
        d.line([(cx - 8, cy + 4), (cx + 8, cy + 4)], fill=(255, 255, 255), width=2)
    elif kind == "economy":  # bar chart
        for bx, bh in ((-14, 10), (-3, 18), (8, 26)):
            d.rectangle([cx + bx, cy + 12 - bh, cx + bx + 8, cy + 12], fill=color)
        d.line([(cx - 18, cy + 12), (cx + 18, cy + 12)], fill=color, width=2)
    elif kind == "china":  # flame
        d.polygon(
            [(cx, cy - 20), (cx + 10, cy - 4), (cx + 14, cy + 6),
             (cx + 6, cy + 16), (cx - 6, cy + 16), (cx - 14, cy + 6),
             (cx - 10, cy - 4)],
            fill=color,
        )
        d.polygon(
            [(cx, cy - 6), (cx + 5, cy + 4), (cx, cy + 12), (cx - 5, cy + 4)],
            fill=(253, 224, 71),
        )
    elif kind == "ukraine":  # lightning bolt (power)
        d.polygon(
            [(cx + 4, cy - 20), (cx - 10, cy + 2), (cx - 1, cy + 2),
             (cx - 5, cy + 20), (cx + 10, cy - 3), (cx + 1, cy - 3)],
            fill=color,
        )
    elif kind == "climate":  # sun
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=color)
        for ang in range(0, 360, 45):
            import math
            a = math.radians(ang)
            x1, y1 = cx + int(14 * math.cos(a)), cy + int(14 * math.sin(a))
            x2, y2 = cx + int(20 * math.cos(a)), cy + int(20 * math.sin(a))
            d.line([(x1, y1), (x2, y2)], fill=color, width=3)


STORIES = [
    dict(kind="defence", kicker="DEFENCE — THE GULF",
         headline="Pentagon probes friendly-fire theory in F-16 loss",
         body="The jet went down on Friday and its pilot was rescued; "
              "investigators are weighing friendly fire.",
         source="The Jerusalem Post — 6 December 2026"),
    dict(kind="africa", kicker="AFRICA — THE GAMBIA",
         headline="Gambia awaits results as Barrow seeks third term",
         body="Voters dropped marbles into drums on Saturday to choose a "
              "president; results are due today.",
         source="Reuters — 6 December 2026"),
    dict(kind="economy", kicker="ECONOMY — UNITED STATES",
         headline="US sheds 6,000 jobs in November",
         body="Payrolls unexpectedly fell by 6,000 last month, the Labor "
              "Department said, as joblessness eased to 4%.",
         source="Associated Press — 6 December 2026"),
    dict(kind="china", kicker="CHINA — FUJIAN",
         headline="26 killed in China tunnel fire",
         body="A truck tyre caught fire in the Jikeng tunnel in Fujian late "
              "on Friday, trapping a bus in smoke.",
         source="Jist Feed — 6 December 2026"),
    dict(kind="ukraine", kicker="UKRAINE — ENERGY",
         headline="Zaporizhzhia plant back on the grid",
         body="The IAEA confirmed the plant was reconnected after repairs to "
              "a power line in south-eastern Ukraine.",
         source="IAEA — 6 December 2026"),
    dict(kind="climate", kicker="CLIMATE — AUSTRALIA",
         headline="Australia warns of wildfires as heat tops 40°C",
         body="A severe heatwave is sweeping inland states, with "
              "temperatures above 40°C and a serious bushfire risk.",
         source="Vietnam.vn — 6 December 2026"),
]

LEAD_HEADLINE = "Five tankers ablaze in the Strait of Hormuz"
LEAD_BODY = (
    "Iran's Revolutionary Guards said five tankers were hit by explosions and "
    "caught fire in the eastern strait while moving crude oil, in a statement "
    "reported around the world this morning. Britain's maritime agency "
    "separately reported tankers struck off the UAE coast."
)
LEAD_SOURCE = ("Sources: IRGC Navy statement, via Times of Israel & Gulf News; "
               "UKMTO — 6 December 2026")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    overlay = draw_scene(d, 26, 116, 972, 176)
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"),
              (0, 0))
    d = ImageDraw.Draw(img)

    # outer border
    d.rectangle([10, 10, W - 11, H - 11], outline=NAVY, width=2)

    # ---- masthead ----
    f_top = SANS_B(16)
    d.text((26, 22), "SUNDAY, 6 DECEMBER 2026", font=f_top, fill=NAVY)
    right = "ONE PAGE  •  SIX STORIES"
    d.text((W - 26 - f_top.getlength(right), 22), right, font=f_top, fill=NAVY)
    f_name = SERIF_B(50)
    name = "THE WORLD IN ONE PAGE"
    d.text(((W - f_name.getlength(name)) / 2, 44), name, font=f_name, fill=INK)
    d.rectangle([26, 102, W - 26, 105], fill=RULE)
    d.rectangle([26, 109, W - 26, 110], fill=RULE)

    # ---- lead scene caption ----
    f_cap = SANS_O(13)
    d.text((26, 294), "ILLUSTRATION — THE STRAIT OF HORMUZ AT DUSK",
           font=f_cap, fill=GRAY)

    # ---- lead story ----
    y = 312
    f_kick = SANS_B(17)
    d.text((26, y), "LEAD STORY  —  THE GULF", font=f_kick, fill=RED)
    y += 26
    f_head = SERIF_B(38)
    head_lines = wrap(LEAD_HEADLINE, f_head, 972)
    for line in head_lines:
        d.text((26, y), line, font=f_head, fill=INK)
        y += 42
    y += 4
    f_body = SANS(20)
    for line in wrap(LEAD_BODY, f_body, 972):
        d.text((26, y), line, font=f_body, fill=(38, 38, 38))
        y += 26
    y += 4
    f_src = SANS_O(16)
    d.text((26, y), LEAD_SOURCE, font=f_src, fill=GRAY)
    y += 20
    d.rectangle([26, y, W - 26, y + 1], fill=CARD_BORDER)
    y += 8

    # ---- story grid: 2 cols x 3 rows ----
    gx, gy = 26, y
    cw, ch, gap = 478, 150, 16
    f_ck = SANS_B(15)
    f_ch = SANS_B(21)
    f_cb = SANS(17)
    f_cs = SANS_O(14)
    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = gx + col * (cw + gap)
        yy = gy + row * (ch + gap)
        accent = ACCENTS[s["kind"]]
        d.rectangle([x, yy, x + cw, yy + ch], fill=CARD_BG,
                    outline=CARD_BORDER, width=1)
        d.rectangle([x, yy, x + 6, yy + ch], fill=accent)
        d.text((x + 18, yy + 11), s["kicker"], font=f_ck, fill=accent)
        draw_icon(d, x + cw - 40, yy + 30, s["kind"], accent)
        hy = yy + 32
        for line in wrap(s["headline"], f_ch, cw - 36 - 62)[:2]:
            d.text((x + 18, hy), line, font=f_ch, fill=INK)
            hy += 25
        by = yy + 86
        for line in wrap(s["body"], f_cb, cw - 36)[:2]:
            d.text((x + 18, by), line, font=f_cb, fill=(58, 58, 58))
            by += 20
        d.text((x + 18, yy + ch - 22), s["source"], font=f_cs, fill=GRAY)

    grid_bottom = gy + 3 * ch + 2 * gap
    # ---- footer ----
    f_foot = SANS(15)
    foot = ("Every story on this page was reported on Sunday 6 December 2026 — "
            "sources are named on each card.")
    d.text(((W - f_foot.getlength(foot)) / 2, grid_bottom + 12), foot,
           font=f_foot, fill=GRAY)
    assert grid_bottom + 12 + 20 <= H - 14, "layout overflow"
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else None
    if out is None:
        out = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    img = build()
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True, compress_level=9)
    print(out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
