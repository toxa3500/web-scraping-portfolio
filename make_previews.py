#!/usr/bin/env python3
"""Render scraped CSV samples as clean table preview images (one per demo).
Used in each demo's README and as Fiverr gig-gallery visuals. Pure PIL."""
import csv
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIAL_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
ARIAL_BLACK = "/System/Library/Fonts/Supplemental/Arial Black.ttf"

BG = (13, 20, 38)
HEADER_BG = (16, 46, 64)
ROW_ALT = (18, 28, 48)
ACCENT = (29, 233, 182)
WHITE = (236, 242, 248)
MUTED = (150, 170, 190)


def font(path, size):
    return ImageFont.truetype(path, size)


def _star(d, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


def draw_stars(d, x, y, n, total=5):
    for i in range(total):
        _star(d, x + 16 + i * 26, y + 22, 11,
              ACCENT if i < n else (60, 78, 96))


def render_table(title, subtitle, headers, rows, widths, out, row_h=46,
                 star_col=None):
    pad = 36
    W = sum(widths) + pad * 2
    head_y = 132
    H = head_y + row_h * (len(rows) + 1) + pad
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 8], fill=ACCENT)
    d.text((pad, 34), title, font=font(ARIAL_BLACK, 34), fill=WHITE)
    d.text((pad, 80), subtitle, font=font(ARIAL, 22), fill=MUTED)

    # header row
    x = pad
    d.rectangle([pad, head_y, W - pad, head_y + row_h], fill=HEADER_BG)
    for h, w in zip(headers, widths):
        d.text((x + 12, head_y + 12), h, font=font(ARIAL_BOLD, 21), fill=ACCENT)
        x += w
    # data rows
    for i, row in enumerate(rows):
        y = head_y + row_h * (i + 1)
        if i % 2 == 1:
            d.rectangle([pad, y, W - pad, y + row_h], fill=ROW_ALT)
        x = pad
        for ci, (cell, w) in enumerate(zip(row, widths)):
            if ci == star_col:
                draw_stars(d, x + 8, y, int(cell))
            else:
                d.text((x + 12, y + 13), str(cell), font=font(ARIAL, 20), fill=WHITE)
            x += w
    im.save(out, "PNG")
    print("wrote", out, f"({W}x{H})")


def clip(s, n):
    s = s.strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def demo1():
    path = os.path.join(HERE, "demo1_ecommerce", "books.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))[:9]
    data = [[clip(r["title"], 34), clip(r["category"], 18),
             f'£{r["price_gbp"]}', int(r["rating"]),
             r["stock_count"]] for r in rows]
    render_table(
        "Demo 1 · E-commerce product scraper",
        "100 products extracted with pagination + detail-page enrichment → books.csv",
        ["Title", "Category", "Price", "Rating", "Stock"],
        data, [430, 210, 110, 140, 90],
        os.path.join(HERE, "demo1_ecommerce", "preview.png"), star_col=3)


def demo2():
    path = os.path.join(HERE, "demo2_quotes", "quotes.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))[:8]
    data = [[clip(r["quote"], 52), clip(r["author"], 20),
             clip(r["author_birthplace"], 26)] for r in rows]
    render_table(
        "Demo 2 · Quotes + authors (pagination + link-following)",
        "100 quotes, 50 authors enriched across pages → quotes.csv",
        ["Quote", "Author", "Birthplace"],
        data, [640, 230, 320],
        os.path.join(HERE, "demo2_quotes", "preview.png"))


def demo3():
    path = os.path.join(HERE, "demo3_dynamic_js", "quotes_js.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))[:8]
    data = [[clip(r["quote"], 56), clip(r["author"], 20)] for r in rows]
    render_table(
        "Demo 3 · Dynamic JS site (Selenium + headless Chrome)",
        "requests saw 0 quotes (JS-rendered) → Selenium rendered & scraped 100",
        ["Quote", "Author"],
        data, [720, 240],
        os.path.join(HERE, "demo3_dynamic_js", "preview.png"))


if __name__ == "__main__":
    demo1()
    demo2()
    demo3()
